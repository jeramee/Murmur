"""Focused HTTP functional tests for the local Voice Desk."""
import json
from pathlib import Path
import sys
import threading
import tempfile
import unittest
from urllib.request import Request, urlopen
from urllib.error import HTTPError
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from handy_bridge import HandyHandler, MurmurHTTPServer, translate


class VoiceDeskTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tempdir = tempfile.TemporaryDirectory()
        cls.server = MurmurHTTPServer(('127.0.0.1', 0), HandyHandler,
                                      voice_config_path=Path(cls.tempdir.name) / 'voice_commands.json')
        cls.worker = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.worker.start()
        cls.base = f'http://127.0.0.1:{cls.server.server_port}'

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.worker.join()
        cls.tempdir.cleanup()

    def test_review_and_assets(self):
        for path, mime, marker in [
            ('/', 'text/html', 'Voice Desk'),
            ('/review', 'text/html', 'id="source"'),
            ('/review/style.css', 'text/css', '.workspace'),
            ('/review/app.js', 'text/javascript', '/v1/chat/completions'),
        ]:
            with self.subTest(path=path), urlopen(self.base + path) as response:
                self.assertEqual(response.headers.get_content_type(), mime)
                self.assertIn(marker, response.read().decode())

    def test_review_uses_existing_translation(self):
        text = "Swarm it on the map. Lock in on login. We're cooked on performance. Show receipts."
        request = Request(self.base + '/v1/chat/completions',
                          data=json.dumps({'model': 'murmur-skills', 'messages': [
                              {'role': 'user', 'content': text}]}).encode(),
                          headers={'Content-Type': 'application/json'})
        with urlopen(request) as response:
            result = json.load(response)['choices'][0]['message']['content']
        self.assertEqual(result, translate(text, 'skills'))
        self.assertIn('Failure reported on performance', result)
        self.assertIn('Relevant Murmur procedures', result)

    def test_plain_dictation_preserves_recognized_text(self):
        text = 'Swarm the city map.'
        request = Request(self.base + '/v1/chat/completions',
                          data=json.dumps({'model': 'murmur-plain', 'messages': [
                              {'role': 'user', 'content': text}]}).encode(),
                          headers={'Content-Type': 'application/json'})
        with urlopen(request) as response:
            result = json.load(response)['choices'][0]['message']['content']
        self.assertEqual(result, text)

    def test_unknown_resource(self):
        with self.assertRaises(HTTPError) as exc:
            urlopen(self.base + '/review/missing.js')
        self.assertEqual(exc.exception.code, 404)
        exc.exception.close()

    def test_voice_command_settings_http_and_persistence(self):
        with urlopen(self.base + '/control/voice-commands') as response:
            initial = json.load(response)
        self.assertEqual(initial['selected_preset'], 'mentat_v1')
        self.assertEqual(initial['phrases']['start_listening'], 'Initiate computation')
        payload = {'selected_preset': 'street', 'phrases': {
            **initial['phrases_by_preset']['street'], 'start_listening': 'Begin dictation'
        }}
        request = Request(self.base + '/control/voice-commands', data=json.dumps(payload).encode(),
                          headers={'Content-Type': 'application/json'}, method='POST')
        with urlopen(request) as response:
            saved = json.load(response)
        self.assertEqual(saved['selected_preset'], 'street')
        self.assertEqual(saved['phrases']['start_listening'], 'Begin dictation')
        with urlopen(self.base + '/control/voice-commands') as response:
            persisted = json.load(response)
        self.assertEqual(persisted['selected_preset'], 'street')
        self.assertEqual(persisted['phrases']['start_listening'], 'Begin dictation')

    def test_voice_command_settings_reject_invalid_phrases(self):
        payload = {'selected_preset': 'mentat_v1', 'phrases': {'start_listening': 'New quadrant'}}
        request = Request(self.base + '/control/voice-commands', data=json.dumps(payload).encode(),
                          headers={'Content-Type': 'application/json'}, method='POST')
        with self.assertRaises(HTTPError) as exc:
            urlopen(request)
        self.assertEqual(exc.exception.code, 400)
        exc.exception.close()


if __name__ == '__main__':
    unittest.main()
