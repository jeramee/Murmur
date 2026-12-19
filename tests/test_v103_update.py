import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference as ir


class UpdateTests(unittest.TestCase):
    def test_exact_update_preserves_context_and_other_content(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'vocab.md'
            p.write_text('# heading\n- lock in => Old\n* lock in | CAD => Different\n- other => Keep\n')
            with patch.object(ir, 'USER_VOCABULARY', p):
                self.assertEqual(ir.update_personal_vocabulary('LOCK IN.', 'New'), 'Updated personal vocabulary')
                self.assertEqual(p.read_text(), '# heading\n- lock in => New\n* lock in | CAD => Different\n- other => Keep\n')
                self.assertEqual(ir.update_personal_vocabulary('lock in', 'New'), 'Already present')

    def test_context_update_and_missing(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'vocab.md'
            p.write_text('- lock in => Global\n* lock in | CAD => Old\n')
            with patch.object(ir, 'USER_VOCABULARY', p):
                self.assertEqual(ir.update_personal_vocabulary('lock in', 'New', 'cad'), 'Updated personal vocabulary')
                self.assertIn('- lock in => Global', p.read_text())
                self.assertIn('* lock in | CAD => New', p.read_text())
                self.assertEqual(ir.update_personal_vocabulary('absent', 'New'), 'Not present')

    def test_duplicates_rejected_without_write(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'vocab.md'
            original = '- lock in => A\n- LOCK IN => B\n'
            p.write_text(original)
            with patch.object(ir, 'USER_VOCABULARY', p):
                with self.assertRaisesRegex(ValueError, 'Multiple matching'):
                    ir.update_personal_vocabulary('lock in', 'C')
                self.assertEqual(p.read_text(), original)

    def test_missing_file_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            with patch.object(ir, 'USER_VOCABULARY', Path(d) / 'missing.md'):
                self.assertEqual(ir.update_personal_vocabulary('lock in', 'New'), 'Not present')
        with self.assertRaises(ValueError):
            ir.update_personal_vocabulary('lock in', 'bad\nmeaning')
