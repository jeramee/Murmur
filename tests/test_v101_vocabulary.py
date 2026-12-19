import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference as ir

class RemovalTests(unittest.TestCase):
    def test_exact_preserves_context(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'personal.md'
            p.write_text('- Lock in => Focus\n* Lock in | CAD => Constrain\n- Other => Else\n')
            with patch.object(ir, 'USER_VOCABULARY', p):
                self.assertEqual(ir.forget_expression('LOCK IN.'), 'Removed 1 personal entry(s)')
                self.assertIn('CAD', p.read_text())
                self.assertIn('Other', p.read_text())
                self.assertEqual(ir.forget_expression('Lock in'), 'Not present')

    def test_context_preserves_exact(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'personal.md'
            p.write_text('- Lock in => Focus\n* Lock in | CAD => Constrain\n')
            with patch.object(ir, 'USER_VOCABULARY', p):
                self.assertEqual(ir.forget_expression('lock in', 'cad'), 'Removed 1 personal entry(s)')
                self.assertIn('- Lock in => Focus', p.read_text())
                self.assertNotIn('CAD', p.read_text())

    def test_missing_and_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            with patch.object(ir, 'USER_VOCABULARY', Path(d) / 'missing.md'):
                self.assertEqual(ir.forget_expression('x'), 'Not present')
        with self.assertRaises(ValueError):
            ir.forget_expression('bad\nentry')
