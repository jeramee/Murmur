# Configuration reference

## Handy

Handy owns speech model/provider selection, language settings, shortcut, and overlay settings. Configure these in Handy's own UI. The packaged Handy default shortcut is a transcription shortcut; preserve or change the owner's setting explicitly. A transcription model is not included in the Murmur release folder and may need to be downloaded by Handy.

## Bridge

The packaged launcher starts the bridge on loopback port `7335`. Direct bridge options are shown by `MurmurBridge.exe --help`; source users can also run `python runtime/handy_bridge.py --help`. Existing options include `--port`, `--open-control`, `--open-review`, `--mode`, `--dispatch-text`, and optional Codex CLI configuration (`--codex-thread`, `--codex-executable`, `--codex-wsl-distro`, `--codex-cd`, `--codex-resume`). Do not expose the bridge on an external interface.

The process environment variable `MURMUR_DATA_DIR` selects the data directory when set. Otherwise packaged builds use the user's `%LOCALAPPDATA%\Murmur` directory for personal vocabulary. The data is deliberately outside the application folder and survives application removal.

## XQC CLI

Run `python runtime/xqc.py --help` for current flags. Supported modes are `auto`, `slang`, `murmur`, `distill`, `speech`, `direct`, and `ai`. AI mode requires a compatible endpoint/model configured through its existing CLI options and a reachable service. Other modes do not imply Codex delivery.

## Direct Codex queue

Start the bridge with `--codex-thread <existing-thread-id-or-name>` and the optional executable/WSL/workdir/resume settings required by the already installed Codex CLI. The route `murmur-codex` is then advertised. Selecting it explicitly queues the processed instruction. A successful CLI response only reports queue acceptance; inspect the target session to establish receipt and execution. No automatic fallback sends the instruction through desktop typing.
