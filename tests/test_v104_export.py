import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference as ir


class ExportTests(unittest.TestCase):
    def test_exports_verbatim_without_changing_source(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'personal.md'
            dest = Path(folder) / 'export.md'
            data = b'# Personal\\r\\n- lock in => Focus\\r\\n* lock in | CAD => Constrain\\r\\n'
            source.write_bytes(data)
            with patch.object(ir, 'USER_VOCABULARY', source):
                self.assertEqual(ir.export_personal_vocabulary(dest), str(dest))
                self.assertEqual(dest.read_bytes(), data)
                self.assertEqual(source.read_bytes(), data)

    def test_existing_destination_not_overwritten(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'personal.md'
            dest = Path(folder) / 'export.md'
            source.write_text('new')
            dest.write_text('old')
            with patch.object(ir, 'USER_VOCABULARY', source):
                with self.assertRaises(FileExistsError):
                    ir.export_personal_vocabulary(dest)
            self.assertEqual(dest.read_text(), 'old')

    def test_missing_source_and_self_export(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'personal.md'
            dest = Path(folder) / 'export.md'
            with patch.object(ir, 'USER_VOCABULARY', source):
                with self.assertRaisesRegex(ValueError, 'does not exist'):
                    ir.export_personal_vocabulary(dest)
                source.write_text('keep')
                with self.assertRaisesRegex(ValueError, 'must differ'):
                    ir.export_personal_vocabulary(source)
                self.assertEqual(source.read_text(), 'keep')
