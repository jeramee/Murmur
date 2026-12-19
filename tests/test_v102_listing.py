import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference as ir


class ListingTests(unittest.TestCase):
    def test_missing_and_empty(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'personal.md'
            with patch.object(ir, 'USER_VOCABULARY', path):
                self.assertEqual(ir.list_personal_vocabulary(), 'No personal vocabulary entries')
                path.write_text('# Header\n', encoding='utf-8')
                self.assertEqual(ir.list_personal_vocabulary(), 'No personal vocabulary entries')

    def test_lists_exact_and_contextual_without_modification(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'personal.md'
            original = '# Header\n- lock in => Focus\n* lock in | CAD => Constrain\nother text\n'
            path.write_text(original, encoding='utf-8')
            with patch.object(ir, 'USER_VOCABULARY', path):
                result = ir.list_personal_vocabulary()
                self.assertEqual(result, '- lock in => Focus\n* lock in | CAD => Constrain')
                self.assertEqual(path.read_text(encoding='utf-8'), original)

    def test_malformed_entries_are_ignored(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'personal.md'
            path.write_text('- => empty\n* phrase | => missing context\n- valid => yes\n', encoding='utf-8')
            with patch.object(ir, 'USER_VOCABULARY', path):
                self.assertEqual(ir.list_personal_vocabulary(), '- valid => yes')
