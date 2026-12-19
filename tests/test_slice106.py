import importlib
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
import intent_reference


class PortablePathsTests(unittest.TestCase):
    def test_frozen_vocabulary_uses_persistent_local_appdata(self):
        with patch.object(sys, 'frozen', True, create=True), patch.dict(os.environ, {'LOCALAPPDATA': 'C:/Users/test/AppData/Local'}, clear=False):
            with patch.dict(os.environ, {'MURMUR_DATA_DIR': ''}):
                module = importlib.reload(intent_reference)
                self.assertEqual(module.USER_VOCABULARY, Path('C:/Users/test/AppData/Local/Murmur/user_vocabulary.md'))
        importlib.reload(intent_reference)

    def test_launcher_classifies_process_path_fixtures(self):
        powershell = shutil.which('powershell.exe') or shutil.which('pwsh.exe')
        if not powershell:
            self.skipTest('PowerShell is unavailable')
        launcher = (Path(__file__).resolve().parents[1] / 'deployment' / 'Launch_Murmur_106.ps1').read_text()
        start = launcher.index('function Get-HandyClassification')
        end = launcher.index('function Get-LauncherStatus', start)
        function = launcher[start:end]
        script = function + "`n$handy = 'C:/repo/Murmur_Portable_106/Handy/handy.exe'`n"
        script += "Get-HandyClassification 'C:/Users/User/AppData/Local/Programs/Murmur/Handy/handy.exe'`n"
        script += "Get-HandyClassification 'C:/original/Handy/handy.exe'`n"
        script = script.replace('`n', '\n')
        result = subprocess.run([powershell, '-NoProfile', '-Command', script], capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.splitlines(), ['Installed Murmur Handy', 'Other/original Handy'])

    def test_explicit_data_directory_wins(self):
        with patch.dict(os.environ, {'MURMUR_DATA_DIR': 'D:/MurmurData'}):
            module = importlib.reload(intent_reference)
            self.assertEqual(module.USER_VOCABULARY, Path('D:/MurmurData/user_vocabulary.md'))
        with patch.dict(os.environ, {'MURMUR_DATA_DIR': ''}):
            importlib.reload(intent_reference)

    def test_deployment_scripts_keep_launch_explicit_and_guard_existing_handys(self):
        deployment = Path(__file__).resolve().parents[1] / 'deployment'
        launcher = (deployment / 'Launch_Murmur_106.ps1').read_text()
        installer = (deployment / 'Install_Murmur_106.ps1').read_text()
        self.assertIn('Get-CimInstance Win32_Process', launcher)
        self.assertIn('murmur-direct', launcher)
        self.assertIn('occupied by a service', launcher)
        self.assertNotIn('Stop-Process', launcher)
        self.assertNotIn('Startup', installer)
        self.assertIn('[switch]$Status', launcher)
        self.assertIn('Get-LauncherStatus', launcher)
        self.assertIn('Installed Murmur Handy is already running', launcher)
        self.assertIn('Another Handy instance is already running', launcher)
        self.assertIn('CommandLine', launcher)
        self.assertIn('Murmur_Portable_', launcher)


class PortableInstallerTests(unittest.TestCase):
    def test_separate_install_succeeds_while_handy_runs_and_active_target_is_guarded(self):
        deployment = Path(__file__).resolve().parents[1] / 'deployment'
        installer = deployment / 'Install_Murmur_106.ps1'
        generated_installer = deployment / 'Murmur_Portable_106_20261217' / 'Install_Murmur_106.ps1'
        if generated_installer.exists():
            self.assertEqual(installer.read_bytes(), generated_installer.read_bytes())
        installer_text = installer.read_text()
        self.assertIn("$activeHandyPath = Join-Path $destination 'Handy\\handy.exe'", installer_text)
        self.assertIn('selected destination is running', installer_text)
        self.assertNotIn('if ($running.Count)', installer_text)

        powershell = shutil.which('powershell.exe') or shutil.which('pwsh.exe')
        if not powershell:
            self.skipTest('PowerShell is unavailable')
        with tempfile.TemporaryDirectory(prefix='murmur106a-installer-') as folder:
            root = Path(folder)
            release = root / 'release'
            (release / 'MurmurBridge').mkdir(parents=True)
            (release / 'Handy').mkdir()
            (release / 'MurmurBridge' / 'MurmurBridge.exe').write_bytes(b'bridge fixture')
            (release / 'Handy' / 'handy.exe').write_bytes(b'handy fixture')
            (release / 'Launch_Murmur_106.ps1').write_text('launcher fixture')
            fixture_installer = release / 'Install_Murmur_106.ps1'
            shutil.copy2(installer, fixture_installer)
            destination = root / 'chosen-install'
            completed = subprocess.run(
                [powershell, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', str(fixture_installer),
                 '-InstallDirectory', str(destination)],
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
            self.assertEqual((destination / 'Handy' / 'handy.exe').read_bytes(), b'handy fixture')
            self.assertEqual((destination / 'Launch_Murmur_106.ps1').read_text(), 'launcher fixture')


if __name__ == '__main__':
    unittest.main()

