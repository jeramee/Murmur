"""Exercise the actual installed bridge, not a patched mock source file."""
import asyncio
import importlib.util
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime'))
from handy_bridge import HandyHandler, codex_command_for
from murmur_mcp import (murmur_resolve_or_wrap, murmur_get_intent_reference,
                        murmur_promote_expression, murmur_codex_queue, murmur_prepare)
from untranslatable import UNTRANSLATABLE_PROMPT_HEADER
import intent_reference


class PipelineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), HandyHandler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.url = f'http://127.0.0.1:{cls.server.server_port}/v1/chat/completions'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def post(self, text, model):
        payload = {'model': model, 'messages': [{'role': 'user', 'content': text}]}
        with urlopen(Request(self.url, data=json.dumps(payload).encode(),
                            headers={'Content-Type': 'application/json'}), timeout=5) as response:
            raw = response.read()
            self.assertEqual(int(response.headers['Content-Length']), len(raw))
            data = json.loads(raw)
        return data['choices'][0]['message']['content'], data.get('murmur_intent')

    def test_live_models_fallback(self):
        for model in ('direct', 'speech', 'skills', 'distill', 'slang'):
            with self.subTest(model=model):
                out, info = self.post('BLEH', 'murmur-' + model)
                self.assertTrue(out.startswith(UNTRANSLATABLE_PROMPT_HEADER))
                self.assertIn('BLEH', out)
                self.assertIn(str(ROOT / 'docs/murmur-intent-reference.md'), out)
                self.assertEqual(info['status'], 'untranslatable')

    def test_clean_plain_and_reference(self):
        normal = 'I bet the authentication documentation needs revision.'
        self.assertEqual(self.post(normal, 'murmur-direct')[0], normal)
        self.assertEqual(self.post('BLEH', 'murmur-plain')[0], 'BLEH')
        self.assertEqual(self.post('Search for "BLEH".', 'murmur-direct')[0], 'Search for "BLEH".')
        out, info = self.post('Swarm it on the city map.', 'murmur-direct')
        self.assertEqual(out, 'Parallelize independent work on the city map where useful; coordinate results.')
        self.assertEqual(info['status'], 'translated')
        self.assertEqual(self.post('Make it less potato.', 'murmur-direct')[1]['status'], 'reference')

    def test_partial_and_engineering(self):
        raw = 'Lock in on login. Turbo-yeet the leftover gremlins.'
        out, info = self.post(raw, 'murmur-skills')
        self.assertEqual(info['status'], 'partial')
        self.assertIn(raw, out)
        self.assertIn('Prioritize login', out)
        self.assertTrue(murmur_prepare(raw).startswith(UNTRANSLATABLE_PROMPT_HEADER))
        self.assertEqual(murmur_resolve_or_wrap(raw, 'engineering')['output'], out)

    def test_codex_http_and_mcp_delivery(self):
        command = codex_command_for('test-session', executable='fake-codex', cd='/tmp', resume=True)
        self.server.codex_command = command
        try:
            with patch('handy_bridge.subprocess.run') as run:
                out, info = self.post('BLEH', 'murmur-codex')
                self.assertEqual(info['status'], 'untranslatable')
                run.assert_called_once_with(command + ['--message', out], check=True, timeout=30, capture_output=True)
                run.reset_mock()
                murmur_codex_queue('BLEH', 'test-session')
                self.assertIn(UNTRANSLATABLE_PROMPT_HEADER, run.call_args.args[0][-1])
        finally:
            self.server.codex_command = None

    def test_reference_promotion_and_conflict(self):
        with tempfile.TemporaryDirectory() as directory:
            guide = Path(directory) / 'guide.md'
            guide.write_text('# Guide\n', encoding='utf-8')
            with patch.object(intent_reference, 'GUIDE', guide):
                self.assertIn('Added', murmur_promote_expression('hyper-griddy', 'Inspect the cache.'))
                self.assertEqual(murmur_promote_expression('hyper-griddy', 'Inspect the cache.'), 'Already present')
                with self.assertRaises(ValueError):
                    murmur_promote_expression('hyper-griddy', 'Delete the cache.')
                self.assertIn('hyper-griddy => Inspect the cache.', murmur_get_intent_reference())
                self.assertEqual(self.post('hyper-griddy', 'murmur-direct')[0], 'Inspect the cache.')

    def test_cli_dry_run_no_executable(self):
        proc = subprocess.run([sys.executable, str(ROOT / 'runtime/handy_bridge.py'),
            '--dispatch-text', 'BLEH', '--codex-thread', 'test-session', '--codex-executable',
            'nonexistent-codex', '--dry-run-codex'], capture_output=True, text=True, check=True)
        command = json.loads(proc.stdout)
        self.assertEqual(command[:4], ['nonexistent-codex', 'queue', '--thread', 'test-session'])
        self.assertIn(UNTRANSLATABLE_PROMPT_HEADER, command[-1])

    @unittest.skipUnless(importlib.util.find_spec('mcp'), 'optional MCP SDK not installed')
    def test_mcp_protocol(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        async def check():
            async with stdio_client(StdioServerParameters(command=sys.executable,
                    args=[str(ROOT / 'runtime/murmur_mcp.py')])) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    names = {t.name for t in (await session.list_tools()).tools}
                    self.assertTrue({'murmur_resolve_or_wrap', 'murmur_get_intent_reference',
                                     'murmur_promote_expression', 'murmur_codex_queue'} <= names)
                    result = await session.call_tool('murmur_resolve_or_wrap', {'text': 'BLEH'})
                    self.assertFalse(result.isError)
                    self.assertIn('Untranslatable Expression', str(result))
                    result = await session.call_tool('murmur_get_intent_reference', {})
                    self.assertFalse(result.isError)
                    self.assertIn('Murmur Intent & Untranslatable Expression Reference', str(result))
        asyncio.run(asyncio.wait_for(check(), timeout=30))

if __name__ == '__main__':
    unittest.main()
