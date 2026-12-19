# Slice 090 — Murmur XQC Voice Desk

**Release:** v0.9.0 preview, December 16, 2026.

## Checkpoint and scope

The owner confirmed v0.8.2 installation: 9 skills tests and 7 bridge/MCP tests passed; the local service exposed six conversion modes. This slice moves from service-level integration to an operator-facing voice-to-prompt workflow. It does not change the original DSL, XQC vocabulary, skills, MCP tools, or Handy configuration. Structured narration and item-specific verdict improvements remain future compiler work rather than new requirements for the first interface.

## Implementation

- The existing Python bridge serves the Voice Desk at `http://127.0.0.1:7335/review`, and continues providing the same `/v1/models` and `/v1/chat/completions` endpoints.
- The compact responsive HTML/CSS/JavaScript interface accepts normal Handy dictation, typed text or pasted text. It keeps the editable transcript and the editable prepared prompt separate.
- Select speech + skills (default), speech, distill, slang guide, Murmur document, or plain text. All six modes are local. The optional existing AI mode remains available through its existing CLI and MCP interfaces, not this UI.
- Automatic preparation is enabled by default with a 500 ms pause after the last transcript edit. Disable it for manual preparation or press Ctrl+Enter.
- Copy the reviewed result, paste it into your selected agent/editor and submit it yourself. Discard clears the take. Failed or obsolete conversions cannot overwrite a newer take. No transcript history, separate audio recording, automatic execution, or extra model calls were added.
- The latency indicator measures only the HTTP translation request from the browser through the local bridge; it does not measure Handy's audio recognition or the 500 ms debounce.
- The bridge's optional `--open-review` switch opens Microsoft Edge app mode on Windows if Edge is found, and otherwise tries the default browser. This is a separate compact window, not yet an always-on-top native overlay.

## Install and operate

Stop the older bridge with Ctrl+C in its PowerShell console. Download the v0.9.0 installer ZIP to Downloads. Run:

```powershell
Expand-Archive -LiteralPath "$HOME\Downloads\Murmur_XQC_v0.9.0_Installer.zip" -DestinationPath "$env:TEMP\MurmurXQC-v0.9.0" -Force; powershell.exe -NoProfile -ExecutionPolicy Bypass -File "$env:TEMP\MurmurXQC-v0.9.0\Install_Murmur_XQC_v0.9.0.ps1"
```

The installer adds the new files, appends the README announcement without replacing its existing text, runs the focused HTTP and bridge regression tests, and starts the local bridge with the review window. Leave the console running. If the window does not open automatically, visit the printed review URL.

In Handy, use its **normal/raw transcription shortcut**, not its separate transcription-with-post-processing shortcut, while the left Dictation box is focused. This prevents translating twice. The downloaded Handy 0.10.3 source confirms these are separate actions (`transcribe` and `transcribe_with_post_process`); actual shortcut bindings are user-configured. If Handy only copies to the clipboard, paste the transcript into the box yourself. The direct Handy post-processing route remains available with your existing Custom provider, model `murmur-skills`, and template `${output}` when you want to bypass the review window.

Suggested owner voice test:

> Swarm it on the city map. Mega cook the cars. Wait, forget the cars. Lock in on gameplay. We're cooked on frame drops. AI, you cooked on the terrain. Show receipts.

Confirm the dictated terms appear in the left box, the prepared result withdraws the vehicle request without losing gameplay and distinguishes failure from praise, then copy/paste into the chosen agent. Do not submit a test prompt if you do not want the agent to act.

Reopen the window later by visiting `http://127.0.0.1:7335/review`, or if the service has stopped run `python runtime/handy_bridge.py --open-review` from the repository root.

## Source and verification

The supplied Handy-main and MCP Python SDK archives were inspected directly. The Handy Rust/React application already provides the capture, shortcut and paste behavior needed here; the existing MCP installation has already passed the owner's actual protocol tests. Neither upstream application was rebuilt, copied into Murmur, or replaced. The Voice Desk is original JavaScript/HTML/CSS; no third-party code was copied. No new dependency is required to run it. The adapted overlay UX uses the approved general input/review/copy pattern, not source from another Murmur project.

Build baseline: supplied Murmur source ZIP plus the delivered 0.8, 0.8.1 and 0.8.2 patches. Results: 3 new HTTP tests, 9 skills tests, and 7 bridge/MCP tests passed (19 total). JavaScript syntax check and simulated DOM/clipboard/fetch workflow checks passed, including auto preparation, stale results, failure preservation, and discard while a conversion is in flight. A real Chromium workflow was attempted but blocked because the browser executable is absent in the build environment. Windows installation, actual rendering, native app window launch, clipboard behavior and live Handy microphone-to-prompt operation have not been verified here. The owner’s actual repository and its external workspace policy files were not accessible, and no remote changes were made.

## Next operational milestone

Qualify the actual Handy voice-to-prompt path on the owner's desktop, then measure cold/warm recognition and total release-to-prompt time. The next small implementation should address whatever friction the owner observes: always-on-top window, hotkey focus or direct paste into the previously active application, and only then additional ASR/model choices or compiler semantics. MCP stays available; Prompt-Rig integration is deferred.
