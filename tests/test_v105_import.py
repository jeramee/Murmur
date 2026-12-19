import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference as ir


class ImportTests(unittest.TestCase):
    def test_merge_and_repeat_preserves_existing(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            active, incoming = root / 'active.md', root / 'import.md'
            active.write_text(ir.USER_HEADER + '\n- Existing => Keep\n', encoding='utf-8')
            incoming.write_text(ir.USER_HEADER + '\n- Existing => Keep\n- Fresh => New meaning\n* Lock in | CAD => Constrain\n', encoding='utf-8')
            with patch.object(ir, 'USER_VOCABULARY', active):
                self.assertEqual(ir.import_personal_vocabulary(incoming), 'Imported 2 personal entry(s)')
                saved = active.read_text(encoding='utf-8')
                self.assertIn('- Existing => Keep', saved)
                self.assertIn('- Fresh => New meaning', saved)
                self.assertIn('* Lock in | CAD => Constrain', saved)
                self.assertEqual(ir.import_personal_vocabulary(incoming), 'No new personal vocabulary entries')
                self.assertEqual(active.read_text(encoding='utf-8'), saved)

    def test_conflict_aborts_entire_merge(self):
        with tempfile.TemporaryDirectory() as d:
            active, incoming = Path(d) / 'active.md', Path(d) / 'import.md'
            active.write_text('- Existing => Keep\n')
            incoming.write_text('- Fresh => New\n- existing => Replace\n')
            with patch.object(ir, 'USER_VOCABULARY', active):
                with self.assertRaisesRegex(ValueError, 'Conflicting personal'):
                    ir.import_personal_vocabulary(incoming)
            self.assertEqual(active.read_text(), '- Existing => Keep\n')

    def test_import_to_missing_destination_and_self_rejection(self):
        with tempfile.TemporaryDirectory() as d:
            active, incoming = Path(d) / 'active.md', Path(d) / 'import.md'
            incoming.write_text('- Fresh => New\n')
            with patch.object(ir, 'USER_VOCABULARY', active):
                self.assertEqual(ir.import_personal_vocabulary(incoming), 'Imported 1 personal entry(s)')
                self.assertIn('- Fresh => New', active.read_text())
                with self.assertRaisesRegex(ValueError, 'must differ'):
                    ir.import_personal_vocabulary(active)

    def test_conflicting_duplicate_import_aborts(self):
        with tempfile.TemporaryDirectory() as d:
            active, incoming = Path(d) / 'active.md', Path(d) / 'import.md'
            active.write_text('unchanged\n')
            incoming.write_text('- Same => First\n- same => Second\n')
            with patch.object(ir, 'USER_VOCABULARY', active):
                with self.assertRaisesRegex(ValueError, 'Conflicting duplicate'):
                    ir.import_personal_vocabulary(incoming)
            self.assertEqual(active.read_text(), 'unchanged\n')
