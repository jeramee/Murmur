# Windows quick start

## Portable folder

1. Extract the release folder to a writable location. Keep `Handy`, `MurmurBridge`, and the PowerShell launch scripts together.
2. Run `Launch_Murmur_106.ps1` from PowerShell. The launcher checks for a competing Handy process and a responsive Murmur bridge before starting Handy. `-Status` reports current state without starting or stopping processes.
3. Open Handy settings and choose its transcription model/provider and shortcut. The actual transcription model is a Handy setting, not a Murmur bridge route. The included package contains Handy's Silero VAD model, but not a Whisper transcription model; first use may require model download.
4. Dictate in a focused application using the configured Handy shortcut. Handy performs the insertion. Choose a Murmur post-processing model in Handy only when that transformation is intended.
5. Optional review: visit `http://127.0.0.1:7335/review` while the bridge is running.

The folder can be copied without an installer, but Handy settings and Murmur personal vocabulary remain in the current Windows user's profile. This is not a self-contained profile migration.

## Install and remove

Run the included installer from the extracted folder:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install_Murmur_106.ps1 -InstallDirectory "$env:LOCALAPPDATA\Programs\Murmur"
```

Choose a destination distinct from any running Handy installation. The installer preserves a separate original Handy application and does not set login startup. Launch explicitly from the chosen destination. To remove the application, close Handy from its tray menu, close the bridge, then remove the chosen application directory. `%LOCALAPPDATA%\Murmur` contains personal vocabulary and is intentionally retained.

## Routes

`murmur-plain` returns the raw recognized text through the bridge contract. Other advertised routes invoke their existing transformations: `murmur-speech`, `murmur-distill`, `murmur-slang`, `murmur-murmur`, `murmur-skills`, and `murmur-direct`. The optional `murmur-codex` route appears only when the bridge is started with a configured Codex target. It is separate from ordinary dictation and does not type into the desktop. A CLI queue acceptance response does not prove execution.

## Live acceptance

Automated tests and portable bridge smoke checks do not establish microphone capture, overlay behavior, global shortcut operation, or focused-application insertion. On the target machine, the owner should dictate a known phrase into a plain text editor, confirm the recognized text and selected transformation, check insertion, and test a personal-vocabulary correction without changing existing settings. Test Codex delivery separately and verify the intended session's receipt/execution independently.
