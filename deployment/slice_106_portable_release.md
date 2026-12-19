# Slice 106 — Portable Windows release

> This is the historic Slice 106 build/install procedure retained for compatibility. Current product documentation is in the repository README and `docs/quick-start.md`. The Slice 112 candidate has additional release documentation copied into its release folder. It is an internal review candidate, not cleared for public redistribution until the Handy brand-asset condition in `THIRD_PARTY_NOTICES.md` is resolved.

Build on Windows with Python and PyInstaller available:

```powershell
python -m pip install pyinstaller
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Build_Murmur_106.ps1 -OutputDirectory .\deployment\Murmur_Portable_106_20261217
```

The build reads the existing `deployment\Handy_Murmur_099` staged release and packages a one-folder `MurmurBridge` executable alongside a copy of Handy and its native DLLs/resources. It does not launch Handy. The verified build output for this work order is `deployment\Murmur_Portable_106_20261217`. Choose a new output directory for subsequent builds; existing releases are preserved.

Quick install to a chosen directory:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Murmur_Portable_106_20261217\Install_Murmur_106.ps1 -InstallDirectory "$env:LOCALAPPDATA\Programs\Murmur"
```

Check runtime status without launching, stopping, or changing any process:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\Murmur\Launch_Murmur_106.ps1" -Status
```

The status operation reports Handy process ownership and any role evidence in its command line, plus whether the local bridge advertises `murmur-direct`. Role remains unknown when the process command line does not establish it. Repeating a launch while that same installed Murmur Handy is running is a successful no-op; a competing Handy remains a blocking condition.

Explicitly launch the installed release:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Programs\Murmur\Launch_Murmur_106.ps1"
```

The installer permits a separate destination while the daily-use Handy is running. If the Handy executable in the selected destination is already running, installation stops before copying so it cannot overwrite an active portable installation. The installer never terminates or restarts Handy. The launcher reports an already-running installed Murmur Handy and exits without spawning another instance; a competing Handy still blocks launch. It checks port 7335 for Murmur's `murmur-direct` model before reuse; if another service occupies the port, it stops. It starts the bridge only when needed, then starts the adjacent staged Handy copy. It does not set login startup, alter hotkeys, or replace installed Handy. Close Handy with its tray menu to stop it; close the bridge console/process separately if needed.

Personal vocabulary lives at `%LOCALAPPDATA%\Murmur\user_vocabulary.md` and survives updates because it is outside the installed folder. Remove the chosen install directory to uninstall. The vocabulary is retained; remove `%LOCALAPPDATA%\Murmur` separately only if its owner wants to discard it. The original release folder can be copied elsewhere; paths are relative except for this per-user data location.

To test installation without touching the daily-use setup, use a separate install directory; installation is allowed while the daily-use Handy remains open. The portable launcher still refuses to start until all Handy instances are closed. Focused installer test: `python -m unittest discover -s tests -p test_slice106.py -k separate_install -v`. Related regressions: `python -m unittest discover -s tests -p test_handy_bridge.py -v`, then the same command with `test_v101_vocabulary.py`, `test_v104_export.py`, and `test_v105_import.py`. The packaged checks are `MurmurBridge\MurmurBridge.exe --help` and a temporary-port HTTP `/v1/models` probe; no Handy launch or keystrokes are needed.

The optional `murmur-codex` route uses the existing `codex queue --thread … --message …` CLI and requires an explicitly configured session. A zero exit confirms that the CLI accepted the queue request; it does not confirm subsequent execution. Live Codex delivery remains owner-operated. The route does not fall back to desktop keystrokes. Dictation, XQC translation, review preparation, and direct Codex queue delivery are separate selections. MCP host operation also remains dependent on the optional MCP SDK and host setup.


Codex direct delivery is an optional bridge configuration, separate from ordinary dictation. To enable it, start the existing bridge with `--codex-thread <existing-session-UUID-or-exact-name>` and only the optional CLI/WSL/workdir/resume flags needed by the owner's existing setup. Select `murmur-codex` for queuing. The response reports CLI acceptance and does not claim session execution; verify execution in Codex. `murmur-direct` prepares text but does not queue it. No automatic fallback sends direct instructions as desktop keystrokes.
