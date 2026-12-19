"""Actual loopback requests exercise the optional direct dictation control."""
import json
from pathlib import Path
import sys
import threading
import time
import unittest
from unittest.mock import patch
from urllib.request import Request, urlopen
from urllib.error import HTTPError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from handy_bridge import HandyHandler, MurmurHTTPServer
from handy_control import describe, COLORS


class ControlTests(unittest.TestCase):
    def setUp(self):
        self.server = MurmurHTTPServer(('127.0.0.1', 0), HandyHandler)
        self.worker = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.worker.start()
        self.base = f'http://127.0.0.1:{self.server.server_port}'

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.worker.join()

    def call(self, path, data=None):
        request = Request(self.base + path, data=None if data is None else json.dumps(data).encode(),
                          headers={'Content-Type': 'application/json'})
        with urlopen(request, timeout=5) as response:
            return json.load(response)

    def mode(self, enabled):
        return self.call('/control/mode', {'enabled': enabled})

    def post(self, text, model='murmur-direct', **extra):
        return self.call('/v1/chat/completions', {'model': model,
            'messages': [{'role': 'user', 'content': text}], **extra})['choices'][0]['message']['content']

    def last(self, outcome, route='direct'):
        deadline = time.monotonic() + 2
        while time.monotonic() < deadline:
            status = self.call('/control/status')
            last = status['last']
            if last and last['result'] == outcome and last['route'] == route:
                return status
            time.sleep(.02)
        self.fail(f'Expected {route}/{outcome}, got {status}')

    def test_arm_bypass_and_rearm(self):
        text = 'Swarm it on the city map.'
        status = self.call('/control/status')
        self.assertTrue(status['enabled'])
        self.assertIsNone(status['last'])
        self.assertIn('Waiting', describe(status)[0])
        self.assertFalse(self.mode(False)['enabled'])
        self.assertEqual(self.post(text), text)
        raw = self.last('raw')
        self.assertEqual(describe(raw)[1], COLORS['raw'])
        self.assertTrue(self.mode(True)['enabled'])
        self.assertNotEqual(self.post(text), text)
        processed = self.last('prepared')
        self.assertEqual(describe(processed)[1], COLORS['prepared'])
        self.assertNotIn(text, str(processed))

    def test_unchanged_and_reference_not_green(self):
        self.assertEqual(self.post('Hello.'), 'Hello.')
        self.assertEqual(describe(self.last('unchanged'))[1], COLORS['unchanged'])
        self.assertIn('Untranslatable Expression', self.post('BLEH'))
        self.assertEqual(describe(self.last('reference'))[1], COLORS['reference'])

    def test_review_and_queue_preserved_while_bypassed(self):
        self.mode(False)
        self.assertIn('Prioritize gameplay', self.post('Lock in on gameplay.', 'murmur-skills', murmur_review=True))
        self.last('prepared', 'review')
        self.server.codex_command = ['codex', 'queue', '--thread', 'example']
        accepted = {'status': 'accepted', 'target': 'Codex CLI queue', 'execution_confirmed': False}
        with patch('handy_bridge.queue_prompt', return_value=accepted) as queue:
            response = self.call('/v1/chat/completions', {'model': 'murmur-codex',
                'messages': [{'role': 'user', 'content': 'Lock in on gameplay.'}]})
            output = response['choices'][0]['message']['content']
            self.assertIn('Prioritize gameplay', output)
            self.assertEqual(response['murmur_delivery'], accepted)
            queue.assert_called_once_with(self.server.codex_command, output)
        snapshot = self.last('accepted', 'queue')
        self.assertIn('execution unconfirmed', describe(snapshot)[0])

    def test_invalid_switch_and_failed_request(self):
        with self.assertRaises(HTTPError) as bad:
            self.mode('false')
        self.assertEqual(bad.exception.code, 400)
        bad.exception.close()
        self.assertTrue(self.call('/control/status')['enabled'])
        with self.assertRaises(HTTPError) as bad:
            self.post('', 'murmur-direct')
        self.assertEqual(bad.exception.code, 400)
        bad.exception.close()
        self.assertEqual(describe(self.last('error'))[1], COLORS['error'])

    def test_processing_failure_is_reported_as_error(self):
        with patch('handy_bridge.convert', side_effect=ValueError('processing unavailable')):
            with self.assertRaises(HTTPError) as failure:
                self.post('Swarm the city map.', 'murmur-direct')
        self.assertEqual(failure.exception.code, 400)
        failure.exception.close()
        self.assertEqual(describe(self.last('error'))[1], COLORS['error'])

    def test_plain_and_discovery_unchanged(self):
        self.assertEqual(self.post('BLEH', 'murmur-plain'), 'BLEH')
        self.last('raw')
        self.assertIn('murmur-direct', [m['id'] for m in self.call('/v1/models')['data']])


if __name__ == '__main__':
    unittest.main()
