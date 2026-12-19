# Slice 097 — Direct dictation activation and status

## Purpose

Handy's native overlay reflects its own recording/audio state. It does not provide confirmation of Murmur's local prompt preparation. Slice 097 adds an original compact always-on-top Murmur control window beside the existing Handy overlay, rather than modifying or rebuilding Handy.

## Apply and run

Apply to the Slice 096 source. Stop any existing bridge before replacing its files. In Windows PowerShell:

```powershell
Set-Location -LiteralPath 'C:\000_OpenClawOwnedWorkspace\repos\Murmur'
Expand-Archive -LiteralPath "$HOME\Downloads\Murmur_Slice097_Dictation_Control_Patch.zip" -DestinationPath (Get-Location).Path -Force
python -m unittest discover -s tests -p test_v097_control.py -v
python runtime/handy_bridge.py --open-control
```

Use the actual local archive location if it differs. Preserve any existing bridge startup options (such as custom port or Codex thread). If the bridge is already running with this patch, launch just the panel with `python runtime/handy_control.py` (add `--port PORT` if nondefault). Closing the panel does not stop the bridge. If the bridge goes offline the panel reports the loss and reconnects when it returns.

## Handy setup (one time)

In Handy enable post-processing, choose the Custom OpenAI-compatible provider, base URL `http://127.0.0.1:7335/v1`, model `murmur-direct`, and custom prompt consisting of exactly `${output}`. Refresh models if needed; disable structured output where offered. Use a local placeholder if a key is required, not an external provider key. For full structured speech-and-skills prompts instead of compact direct translation select `murmur-skills`. Normal raw Handy transcription bypasses the server entirely. Assign separate free shortcuts in Handy's shortcut settings to normal Transcribe and Transcribe with Post-Processing. Example: Ctrl+Space for raw, Ctrl+Shift+Space for processed, if unoccupied. Retain existing bindings if preferred. Handy's exact labels and installed version may differ. Leave auto-submit off for operational qualification.

1. Click Murmur on the new panel and refocus the target editor or AI composer.
2. Use Handy's actual configured post-processing shortcut. The local bridge processes returned text; Handy handles text insertion.
3. Watch the panel's last result. Test with "Swarm it on the city map." in a draft. Expected in direct mode: "Parallelize independent work on the city map where useful; coordinate results."
4. Click Raw, refocus the same target, and use the same post-processing shortcut with the same dictation: expect the original transcript. Click Murmur to rearm.
5. The Voice Desk button opens the existing separate review-and-copy workflow. Use raw Handy transcription in its source box, not post-processing, to avoid double conversion.

The panel does not initiate recording itself or register new global hotkeys. Handy already owns those actions. The two panel buttons set the direct HTTP route's next processing mode, not the microphone state. The armed state is blue; green is reserved for successful preparation or queue acceptance. The last result is timestamped (it is not a live microphone indicator).

## Result meanings

- Blue Murmur armed: direct HTTP post-processing is enabled; not yet proof of a processed take.
- Gray Raw pass-through: direct post-processing returns its input unchanged. Gray last result also means unchanged or explicit plain response.
- Green Processed: bridge returned changed output to a calling client. Not confirmation of paste, submission, or model execution.
- Amber Reference prompt: fallback was produced for a partial or unresolved expression.
- Red Error/offline: request failed or control cannot reach bridge.
- Queue accepted is explicitly labeled and does not claim execution.

State is in memory and defaults to Murmur armed on restart. The control switch affects direct HTTP non-review and non-queue requests only; the existing explicit Engineering Mode review and native Codex queue delivery preserve their configured semantics. Results label direct/review/queue. The control does not monitor raw native Handy takes (they never call the bridge), intercept microphone audio, retain text, send to an external AI, edit Handy settings, or change personal vocabulary. Latest result persists in the panel until another bridge response; read the timestamp and route. No recording, insertion, or submit confirmation is inferred. The original Handy overlay remains untouched.

## Verification

Five targeted HTTP functional tests passed, including arm/bypass/rearm, changed vs unchanged and reference output, review and queue preservation, invalid control state, error and plain/model discovery. Sixteen relevant regressions passed (Direct, Voice Desk, Slice 096 Learning). Total 21 passed; none failed or skipped. The normal Codex queue calls were mocked; the existing MCP learning test exercised real local MCP protocol. Python compilation and bridge CLI help succeeded. Python Tk is present in the build environment but no display server is available; native GUI rendering, Windows activation, actual Handy microphone/paste, and real Codex submission are untested. Python installations without Tk may use the existing distinct Handy shortcuts and headless bridge; no extra Python package is required with a standard desktop Python/Tk installation.

Source: reconstructed Slice 096 snapshot, not owner live repo. External OpenClaw workspace policy files are unavailable in this environment; no owner-side files were changed. Handy upstream repository documents separate transcription and post-process commands: https://github.com/cjpais/Handy .
