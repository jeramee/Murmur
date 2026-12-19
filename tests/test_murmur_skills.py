import asyncio
import importlib.util
import json
import sys
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.request import Request, urlopen
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from handy_bridge import HandyHandler, translate
from murmur_skills import list_skills, get_skill, prepare
from murmur_mcp import murmur_list_skills, murmur_get_skill, murmur_prepare


class MurmurSkillTests(unittest.TestCase):
    def test_catalog_and_markdown(self):
        names = {item['name'] for item in list_skills()}
        self.assertEqual(names, {'swarm', 'cook', 'rotify', 'narrate', 'verdict', 'recalibrate', 'receipts', 'distill', 'murmur-learn'})
        for item in list_skills():
            with self.subTest(skill=item['name']):
                self.assertIn('name: ' + item['name'], get_skill(item['name']))
                self.assertTrue(item['description'])
        with self.assertRaises(ValueError):
            get_skill('../README')

    def test_active_swarm_and_receipts_only(self):
        result = prepare('Swarm it on the city map. Show receipts.')
        self.assertIn('# Swarm', result)
        self.assertIn('# Receipts', result)
        self.assertNotIn('# Cook', result)
        self.assertIn('city map', result)

    def test_withdrawn_and_uncertain_procedures(self):
        for text in ('Mega cook the cars. Actually, forget the cars. Lock in on gameplay.',
                     'Swarm it. Scratch that.', 'Swarm it. Scratch that: focus on controls.',
                     'Swarm it. Actually, do not swarm it.', 'Swarm it. Stop swarming.'):
            with self.subTest(text=text):
                self.assertNotIn('## Relevant Murmur procedures', prepare(text))

    def test_praise_negation_literal_question_dialogue(self):
        for text in ('AI, you cooked there. We’re cooked on frame rates.', 'Do not swarm it.',
                     'Can you swarm it?', '"Swarm it" is a phrase.', 'Agent: Swarm it.',
                     'Cooked dinner.', 'Please fix the typo.'):
            with self.subTest(text=text):
                self.assertEqual(prepare(text), translate(text))

    def test_named_skill_selection(self):
        text = 'Bonk one is garbage. Two is mid. Three, absolute cinema. Preserve three.'
        result = prepare(text, ['verdict', 'verdict'])
        self.assertEqual(result.count('\n# Verdict\n'), 1)
        self.assertIn('Bonk one is garbage', result)
        self.assertIn('Preserve three', result)
        self.assertEqual(prepare(text, []), translate(text))

    def test_narration_and_other_cues(self):
        for text, title in [('Narrate it. The door does not open.', 'Narrate'),
                            ('Review the variants. Bonk one is garbage.', 'Verdict'),
                            ('Rotify the login screen.', 'Rotify'),
                            ('Recalibrate the UI.', 'Recalibrate'),
                            ('Distill this prompt.', 'Distill'),
                            ('Mega cook the cars.', 'Cook')]:
            with self.subTest(text=text):
                self.assertIn('\n# ' + title + '\n', prepare(text))

    def test_http_roundtrip_and_unchanged_mode(self):
        text = 'Swarm it on the city map. Show receipts.'
        with ThreadingHTTPServer(('127.0.0.1', 0), HandyHandler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                base = f'http://127.0.0.1:{server.server_port}/v1'
                with urlopen(base + '/models', timeout=5) as response:
                    self.assertIn('murmur-skills', [m['id'] for m in json.load(response)['data']])
                with patch('handy_bridge.semantic_translate') as ai:
                    for model, expected in [('murmur-skills', prepare(text)), ('murmur-speech', translate(text))]:
                        request = Request(base + '/chat/completions', data=json.dumps({'model': model, 'messages': [{'role': 'user', 'content': text}]}).encode(), headers={'Content-Type': 'application/json'})
                        with urlopen(request, timeout=5) as response:
                            self.assertEqual(json.load(response)['choices'][0]['message']['content'], expected)
                    ai.assert_not_called()
            finally:
                server.shutdown()
                thread.join()

    def test_mcp_functions(self):
        self.assertEqual(murmur_list_skills(), list_skills())
        self.assertEqual(murmur_get_skill('swarm'), get_skill('swarm'))
        self.assertEqual(murmur_prepare('Review the variants.', ['verdict']), prepare('Review the variants.', ['verdict']))

    @unittest.skipUnless(importlib.util.find_spec('mcp'), 'optional MCP SDK not installed')
    def test_mcp_protocol_new_tools(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        async def run():
            async with stdio_client(StdioServerParameters(command=sys.executable, args=[str(Path(__file__).resolve().parents[1] / 'runtime/murmur_mcp.py')])) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    names = {t.name for t in (await session.list_tools()).tools}
                    self.assertTrue({'murmur_translate', 'murmur_list_skills', 'murmur_get_skill', 'murmur_prepare'} <= names)
                    for name, args, expected in [('murmur_list_skills', {}, 'swarm'), ('murmur_get_skill', {'name':'verdict'}, 'Verdict'), ('murmur_prepare', {'text':'Swarm it.'}, '# Swarm')]:
                        result = await session.call_tool(name, args)
                        self.assertFalse(result.isError)
                        self.assertIn(expected, '\n'.join(getattr(c, 'text', '') for c in result.content))
        asyncio.run(asyncio.wait_for(run(), timeout=30))

if __name__ == '__main__':
    unittest.main()
