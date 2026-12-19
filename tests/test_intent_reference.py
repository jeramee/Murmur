import sys, unittest, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from intent_reference import resolve
from handy_bridge import complete, translate

class ReferenceTests(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(resolve('Make it less potato.')[1]['status'], 'reference')
        self.assertIn('Improve quality', translate('Make it less potato.', 'direct'))
    def test_unknown(self):
        self.assertEqual(resolve('Something unintelligible.')[1]['status'], 'unresolved')
        self.assertEqual(translate('Something unintelligible.', 'direct'), 'Something unintelligible.')
    def test_context_preserved(self):
        for text in ['Do not make it less potato.', '"Make it less potato."', 'Make it less potato?']:
            self.assertEqual(resolve(text)[0], text)
    def test_edit_and_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'ref.md'
            p.write_text('- custom phrase => Inspect login.', encoding='utf-8')
            self.assertEqual(resolve('Custom phrase!', p)[0], 'Inspect login.')
            p.write_text('- custom phrase => Inspect login.\n- custom phrase => Inspect map.', encoding='utf-8')
            self.assertEqual(resolve('custom phrase', p)[1]['status'], 'unresolved')
            p.unlink()
            self.assertIn('unavailable', resolve('custom phrase', p)[1]['detail'])
    def test_existing_priority(self):
        self.assertEqual(resolve('Swarm it on the city map.')[1]['status'], 'translated')
    def test_review_metadata(self):
        result = complete({'model':'murmur-skills','messages':[{'role':'user','content':'Make it less potato.'}]})
        self.assertEqual(result['murmur_intent']['status'], 'reference')
        self.assertIn('Improve quality', result['choices'][0]['message']['content'])
