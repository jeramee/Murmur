import sys, unittest, subprocess
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from handy_bridge import complete, translate
from murmur_mcp import murmur_translate

class DirectTests(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(translate('Hello.', 'direct'), 'Hello.')
    def test_swarm(self):
        self.assertEqual(translate('Swarm it on the city map.', 'direct'), 'Parallelize independent work on the city map where useful; coordinate results.')
    def test_withdrawal(self):
        result = translate('Mega cook the cars. Scratch that. Lock in on gameplay.', 'direct')
        self.assertTrue(result.startswith('Prioritize gameplay'))
        self.assertIn('Withdrawn instructions (do not execute)', result)
    def test_quote(self):
        text = 'He said "Swarm it."'
        self.assertEqual(translate(text, 'direct'), text)
    def test_mcp(self):
        self.assertEqual(murmur_translate('Hello.', 'direct'), 'Hello.')
    def test_queue(self):
        payload = {'model':'murmur-codex','messages':[{'role':'user','content':'Lock in on gameplay.'}]}
        with patch('handy_bridge.subprocess.run') as run:
            with self.assertRaises(ValueError): complete(payload)
            run.assert_not_called()
            result = complete(payload, ['codex','queue','--thread','test'])
            run.assert_called_once_with(['codex','queue','--thread','test','--message',result['choices'][0]['message']['content']],check=True,timeout=30,capture_output=True)
    def test_queue_failure(self):
        with patch('handy_bridge.subprocess.run', side_effect=subprocess.TimeoutExpired('codex',30)):
            with self.assertRaises(subprocess.TimeoutExpired):
                complete({'model':'murmur-codex','messages':[{'role':'user','content':'Hello.'}]}, ['codex','queue','--thread','test'])
    def test_queue_reports_cli_acceptance_only_and_propagates_rejection(self):
        payload = {'model':'murmur-codex','messages':[{'role':'user','content':'Hello.'}]}
        with patch('handy_bridge.subprocess.run', return_value=subprocess.CompletedProcess('codex', 0)) as run:
            result = complete(payload, ['codex','queue','--thread','test'])
        self.assertEqual(result['choices'][0]['finish_reason'], 'stop')
        run.assert_called_once()
        with patch('handy_bridge.subprocess.run', side_effect=subprocess.CalledProcessError(1, 'codex', stderr=b'rejected')):
            with self.assertRaises(subprocess.CalledProcessError):
                complete(payload, ['codex','queue','--thread','test'])
        with patch('handy_bridge.subprocess.run', side_effect=FileNotFoundError('codex missing')):
            with self.assertRaises(FileNotFoundError):
                complete(payload, ['codex','queue','--thread','test'])

    def test_cli(self):
        result = subprocess.run([sys.executable,str(Path(__file__).resolve().parents[1]/'runtime/xqc.py'),'--mode','direct','--text','Hello.'],capture_output=True,text=True,check=True)
        self.assertEqual(result.stdout.strip(),'Hello.')
