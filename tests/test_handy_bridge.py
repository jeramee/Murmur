import asyncio
import importlib.util
import json
import tempfile
import sys
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from handy_bridge import HandyHandler, MODEL_IDS, MurmurHTTPServer, translate
from murmur_mcp import murmur_translate


class HandyBridgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.server = MurmurHTTPServer(('127.0.0.1', 0), HandyHandler,
                                      voice_config_path=Path(cls.tempdir.name) / 'voice_commands.json')
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}/v1'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        cls.tempdir.cleanup()

    def post(self, text, model='murmur-speech', **fields):
        payload = {'model': model, 'messages': [{'role': 'user', 'content': text}], **fields}
        req = Request(self.base + '/chat/completions', data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
        with urlopen(req, timeout=5) as response:
            return json.load(response)['choices'][0]['message']['content']

    def test_model_discovery(self):
        with urlopen(self.base + '/models', timeout=5) as response:
            self.assertEqual(tuple(m['id'] for m in json.load(response)['data']), MODEL_IDS)

    def test_actual_http_raw_dictation_and_correction(self):
        text = "Um, mega cook the cars. Wait, actually, forget the cars. Lock in on gameplay. We're cooked on frame rates. AI, you cooked on the terrain, though."
        result = self.post(text)
        self.assertEqual(result, translate(text))
        self.assertIn('Withdrawn instructions', result)
        self.assertIn('Prioritize gameplay', result)
        self.assertIn('Failure reported on frame rates', result)
        self.assertIn('Positive feedback', result)

    def test_representative_dictation_preserves_raw_route_and_valid_response(self):
        text = 'Swarm the city map.'
        payload = {'model': 'murmur-plain', 'messages': [{'role': 'user', 'content': text}]}
        request = Request(self.base + '/chat/completions', data=json.dumps(payload).encode(),
                          headers={'Content-Type': 'application/json'})
        with urlopen(request, timeout=5) as response:
            data = json.load(response)
            self.assertEqual(response.status, 200)
            self.assertEqual(data['choices'][0]['message']['content'], text)
            self.assertEqual(data['model'], 'murmur-plain')
        # The direct route keeps its established transformation semantics.
        self.assertEqual(self.post(text, 'murmur-direct'), translate(text, 'direct'))

    def test_boundary_commands_are_consumed_for_both_presets(self):
        expected = {
            'paragraph_break': '\n\n',
            'new_prompt_section': '\n\n---\n\n',
        }
        settings = self.server.voice_commands
        for preset in ('mentat_v1', 'street'):
            settings.update(preset)
            for action, boundary in expected.items():
                phrase = settings.phrases()[action]
                with self.subTest(preset=preset, action=action):
                    response = self.post(phrase, 'murmur-direct')
                    self.assertEqual(response, boundary)
                    self.assertNotIn(phrase, response)

    def test_custom_boundary_phrase_and_non_commands_keep_existing_route_behavior(self):
        self.server.voice_commands.update('mentat_v1', {'paragraph_break': 'Break this paragraph'})
        self.assertEqual(self.post('Break this paragraph', 'murmur-direct'), '\n\n')
        self.assertEqual(self.post('New quadrant', 'murmur-direct'), translate('New quadrant', 'direct'))
        ordinary = 'Please add a new quadrant to the map.'
        self.assertEqual(self.post(ordinary, 'murmur-direct'), translate(ordinary, 'direct'))
        sample = 'Swarm the city map.'
        self.assertEqual(self.post(sample, 'murmur-plain'), sample)

    def test_other_recognized_actions_remain_inert(self):
        settings = self.server.voice_commands
        settings.update('mentat_v1')
        before = self.server.control.snapshot()['enabled']
        with patch('handy_bridge.queue_prompt') as queue:
            for action in ('start_listening', 'pause_listening', 'resume_listening',
                           'submit_to_ai', 'stop_session', 'correction_mode'):
                phrase = settings.phrases()[action]
                with self.subTest(action=action):
                    result = self.post(phrase, 'murmur-direct')
                    self.assertNotIn(result, ('\n\n', '\n\n---\n\n'))
            queue.assert_not_called()
        self.assertEqual(self.server.control.snapshot()['enabled'], before)

    def test_unicode_plain_and_no_model_call(self):
        text = 'I’m cooked. Café — 日本語.'
        with patch('handy_bridge.semantic_translate') as ai:
            self.assertEqual(self.post(text, 'murmur-plain'), text)
            self.assertEqual(self.post(text), translate(text))
            ai.assert_not_called()

    def test_invalid_requests(self):
        for text, model, extra in [('', 'murmur-speech', {}), ('a', 'bad', {}), ('a', 'murmur-speech', {'stream': True}), ('a','murmur-speech', {'response_format':{'type':'json_schema'}})]:
            with self.subTest(model=model, extra=extra), self.assertRaises(HTTPError) as error:
                self.post(text, model, **extra)
            self.assertEqual(error.exception.code, 400)
            error.exception.close()

    def test_mcp_tool_shared_translation(self):
        text = 'Lock in on login. AI, you cooked there.'
        self.assertEqual(murmur_translate(text), self.post(text))
        self.assertEqual(murmur_translate(text, 'plain'), text)

    def test_explicit_ai_tool_routes_to_existing_translator(self):
        with patch('handy_bridge.semantic_translate', return_value='Prepared prompt') as ai:
            self.assertEqual(murmur_translate('Some text', 'ai'), 'Prepared prompt')
            ai.assert_called_once()


    @unittest.skipUnless(importlib.util.find_spec('mcp'), 'optional MCP SDK not installed')
    def test_mcp_stdio_round_trip(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        server = Path(__file__).resolve().parents[1] / 'runtime' / 'murmur_mcp.py'
        async def exercise():
            async with stdio_client(StdioServerParameters(command=sys.executable, args=[str(server)])) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    tools = await session.list_tools()
                    self.assertIn('murmur_translate', [tool.name for tool in tools.tools])
                    result = await session.call_tool('murmur_translate', {'text': 'Lock in on login.', 'mode': 'speech'})
                    self.assertFalse(result.isError)
                    self.assertIn('Prioritize login', result.content[0].text)
        asyncio.run(asyncio.wait_for(exercise(), timeout=30))


if __name__ == '__main__':
    unittest.main()
