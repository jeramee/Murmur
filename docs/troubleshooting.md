# Troubleshooting

## Launcher says the bridge is unavailable

Run `Launch_Murmur_106.ps1 -Status`. Confirm the bridge is listening at `127.0.0.1:7335`, and check whether another service owns the port. Do not start another bridge on the occupied port. Choose a coordinated alternate port only when the Handy endpoint is configured to match.

## Another Handy instance blocks launch

The launcher prevents competing Handy instances. Close the intended other instance using its own UI before launching Murmur, or use the already-running Murmur instance. The launcher does not terminate processes.

## Transcription does not start

Check Handy's selected transcription model/provider, language, permissions, and first-use model download. The Murmur package does not include a Whisper transcription model. Verify the bridge is healthy separately with `-Status` or `http://127.0.0.1:7335/v1/models`.

## Text is raw or transformed unexpectedly

Handy sends the selected model ID in the request. Check Handy's configured post-processing model and the route list at `/v1/models`. `murmur-plain` is the raw-text route; processed routes have different existing transformations. Do not use `murmur-codex` for ordinary focused-app dictation.

## Personal vocabulary is not applied

Check `%LOCALAPPDATA%\Murmur\user_vocabulary.md` or the existing Voice Desk/control interface. Preserve a copy before editing vocabulary manually. Confirm the configured data directory if `MURMUR_DATA_DIR` is set.

## Codex route is not available or delivery fails

`murmur-codex` is advertised only when the bridge starts with a target thread. Verify the existing Codex CLI is available and the thread is valid. A CLI accepted/queued result does not prove the session executed the instruction. Transport errors and rejected queue commands are reported by the bridge; there is no fallback to desktop typing.

## Uninstall

Close Handy from its tray menu and close the bridge before removing the chosen application folder. The install folder is separate from `%LOCALAPPDATA%\Murmur`, which stores personal vocabulary and is retained.
