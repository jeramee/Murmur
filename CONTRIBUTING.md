# Contributing and building

## Running from source

From a clean checkout of the public source repository (without any Windows binaries), you can run:

- **XQC CLI, local HTTP bridge, Voice Desk, and Tkinter control panel:** Python 3 standard library only (`python runtime/xqc.py --help`, `python runtime/handy_bridge.py --help`, `python runtime/handy_control.py --help`).
- **Murmur DSL (`runtime/murmur.py`):** Requires `PyYAML` (`pip install pyyaml`).
- **Optional MCP server (`runtime/murmur_mcp.py`):** Requires the optional `mcp` Python SDK.
- **Automated tests:** `python -m unittest discover -s tests -v` (Windows PowerShell installer/launcher checks skip automatically on non-PowerShell hosts).

## Windows portable packaging requirements

For Windows packaging, use the repository's existing build path: Python 3.13, PyInstaller, PowerShell, and an externally supplied staged Handy binary directory (`deployment/Handy_Murmur_099`, or another path passed via `-HandyRelease`). **The staged Handy directory is intentionally excluded from the public GitHub source repository** because Handy's source is not part of this repo and its branding assets are not cleared for redistribution. The build script packages `MurmurBridge.exe` from `runtime/handy_bridge.py` and copies the supplied Handy folder; it does not download or rebuild Handy.

Install the build-only tool if needed:

```powershell
python -m pip install pyinstaller
```

Build into a new output directory so earlier release folders are preserved:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Build_Murmur_106.ps1 -OutputDirectory .\deployment\Murmur_XQC_RC_20261218
```

The script produces the portable folder. Zip that folder for transport; retain the folder for direct portable use. The existing PowerShell installer can copy the release to a selected install directory.

## Tests

Run the test module relevant to the changed area, then a small nearby regression set. The repository uses Python `unittest`:

```powershell
python -m unittest discover -s tests -p test_handy_bridge.py -v
python -m unittest discover -s tests -p test_slice106.py -v
```

Tests must mock desktop delivery and Codex CLI interactions. Do not register global hotkeys, inject keystrokes, launch a second Handy, or submit to a live Codex session from automated tests.

## Scope and review

Keep existing bridge model IDs, request contracts, vocabulary behavior, and route semantics stable. Changes to route meaning need explicit product review. Optional MCP and Codex CLI integrations must remain optional for ordinary dictation. Do not claim mocked tests establish microphone, overlay, or desktop insertion behavior.

## Attribution and redistribution

Review `THIRD_PARTY_NOTICES.md` before making a public package. Public redistribution of the bundled Handy executable/assets requires resolution of its upstream branding conditions. The repository's Murmur license does not grant rights to third-party assets.
