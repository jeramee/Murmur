"""Operational repair: an Engineering lookup miss must reach the reference prompt."""
import json
import subprocess
import sys
import threading
import unittest
from pathlib import Path
from http.server import ThreadingHTTPServer
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime'))
from handy_bridge import HandyHandler
from murmur_mcp import murmur_resolve_or_wrap
from untranslatable import UNTRANSLATABLE_PROMPT_HEADER

class ReviewRoutingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(('127.0.0.1', 0), HandyHandler)
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()

    def post(self, text, model='murmur-skills', review=True):
        payload = {'model': model, 'messages': [{'role': 'user', 'content': text}],
                   'murmur_review': review}
        with urlopen(Request(self.base + '/v1/chat/completions',
                             data=json.dumps(payload).encode(),
                             headers={'Content-Type': 'application/json'}), timeout=5) as resp:
            data = json.load(resp)
        return data['choices'][0]['message']['content'], data.get('murmur_intent')

    def test_screenshot_and_other_lookup_miss(self):
        for text in ('fifteen Blah Blah Blah. nonsense BLA', 'flarn drebbo glimmerflux'):
            with self.subTest(text=text):
                output, info = self.post(text)
                self.assertTrue(output.startswith(UNTRANSLATABLE_PROMPT_HEADER))
                self.assertIn(text, output)
                self.assertIn(str(ROOT / 'docs/murmur-intent-reference.md'), output)
                self.assertIn('references/intent_reference.md', output)
                self.assertIn('does not establish that the wording is nonsense', output)
                self.assertEqual(info['status'], 'untranslatable')

    def test_review_plain_and_resolved_preserved(self):
        self.assertEqual(self.post('Hello.', 'murmur-plain')[0], 'Hello.')
        for text, status in [('Swarm it on the city map.', 'translated'),
                             ('Make it less potato.', 'reference')]:
            result, info = self.post(text)
            self.assertFalse(result.startswith(UNTRANSLATABLE_PROMPT_HEADER))
            self.assertEqual(info['status'], status)

    def test_normal_direct_unchanged_without_review(self):
        text = 'Please inspect the authentication documentation.'
        self.assertEqual(self.post(text, 'murmur-direct', False)[0], text)

    def test_mcp_and_cli_engineering(self):
        text = 'flarn drebbo glimmerflux'
        result = murmur_resolve_or_wrap(text, 'engineering')
        self.assertTrue(result['output'].startswith(UNTRANSLATABLE_PROMPT_HEADER))
        cli = subprocess.run([sys.executable, str(ROOT / 'runtime/handy_bridge.py'),
            '--mode', 'engineering', '--dispatch-text', text], capture_output=True,
            encoding='utf-8', check=True)
        self.assertTrue(cli.stdout.startswith(UNTRANSLATABLE_PROMPT_HEADER))

    def test_served_ui_requests_review(self):
        with urlopen(self.base + '/review/app.js') as resp:
            self.assertIn('murmur_review: true', resp.read().decode())

if __name__ == '__main__':
    unittest.main()
