# Murmur XQC v0.9.4 — Slice 094 Live Pipeline Integration

**Date:** December 16, 2026  
**Baseline:** Owner-uploaded Murmur_Latest_Source.zip with v0.9.1, v0.9.2 and v0.9.3 installed. The Gemini v0.9.4 attempt was not verified or applied in this snapshot.

## Implementation

- The existing bridge now calls the v0.9.3 assessment/formatter as part of normal translation. The original approved fallback header is unchanged. HTTP translation (direct, speech, skills, distill, slang), explicit MCP prepare/translate and Codex queue delivery share the same result.
- Direct Dictation remains compact for ordinary and resolved input; plain mode is completely untouched. Explicit AI mode and structured Murmur workflow documents retain their prior behavior. The standalone XQC converter retains its existing semantics; the live bridge and MCP are the delegation entry points.
- Fallback retains original transcription, local compact resolution when present, and the locally prepared Engineering Mode draft, where applicable. The response exposes partial/untranslatable status. Reference links include repository-relative and actual absolute paths, plus conventional WSL mount paths on Windows. These are path hints, not proof the target harness can access them.
- Removed the small ordinary-word allowlist as an indicator of failure. It was not an English dictionary and would flag valid dictation. Explicit noise markers, selected unfamiliar slang and documented phonetic ambiguity cues drive fallback. Quoted literals are excluded. Known local vocabulary remains supported. Unknown wording without a detectable cue is retained; no claim of general semantic recognition.
- Both existing reference documents remain intact. The existing exact matcher also reads explicitly promoted expressions from docs/murmur-intent-reference.md. MCP provides read, explicit append, resolve-or-wrap and explicitly targeted queue tools. Promotion rejects conflicting meanings and does not automatically learn from AI output. Existing deterministic conversion takes precedence.
- Existing Codex queue command construction reused; optional --codex-cd, --codex-resume, --dispatch-text, --mode and --dry-run-codex supported. Engineering Mode remains a review surface and cannot auto-submit. HTTP delivery still requires the explicit murmur-codex model and configured session. No new dependencies or source mutation scripts.
- The prior v0.9.3 appended bridge hook was replaced by a direct import of the original helper for compatibility; the bridge now uses the same assessor/formatter directly to produce accurate status alongside output.

## Install

Place Murmur_XQC_Slice_v094_Patch.zip and Install_Murmur_XQC_v0.9.4.ps1 together in a directory of your choice. Stop any running bridge. From that directory, run:

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\Install_Murmur_XQC_v0.9.4.ps1

The installer replaces only the supplied files and runs the focused tests and relevant regression bundle. It does not start a bridge, open Explorer, initialize Git, generate hashes, migrate the repository to WSL or submit an agent task.

Restart:

    Set-Location -LiteralPath 'C:\000_OpenClawOwnedWorkspace\repos\Murmur'
    python runtime/handy_bridge.py

Handy: existing local provider http://127.0.0.1:7335/v1 and murmur-direct. Engineering Mode: http://127.0.0.1:7335/review (raw dictation shortcut). Test BLEH, ordinary prose, Swarm it on the city map, and Lock in on login. Turbo-yeet the leftover gremlins. Verify original text, references and any translated portions. No audio is recoverable when there is no transcription.

Optional safe Codex preview (no execution):

    python runtime/handy_bridge.py --dispatch-text "BLEH" --codex-thread "ACTUAL_SESSION_ID" --dry-run-codex

For configured live delivery start the bridge with --codex-thread and optionally --codex-wsl-distro eMachination_Factory or --codex-executable. Select murmur-codex only when intentionally targeting the session; disable Handy paste/Auto Submit to prevent duplicates. Queue acceptance is not execution. If timeout occurs, inspect the target before retrying. WSL path hints assume default /mnt drive mapping.

MCP tools (restart existing MCP server after installation): murmur_resolve_or_wrap, murmur_get_intent_reference, murmur_promote_expression, murmur_codex_queue. The last two have explicit write/queue side effects; use only when requested.

## Verification

7 new tests passed (actual local HTTP endpoint and Content-Length, plain/clean/reference handling, partial fallback, simulated Codex delivery, explicit reference promotion/conflicts, CLI dry run, actual MCP stdio discovery/call).
41 relevant regression tests passed (untranslatable 8, direct 8, reference 6, Handy bridge 7, skills 9, Voice Desk 3). Total 48 passed, zero failed or skipped. The SDK emitted a nonfatal settings forward-reference warning. Unchanged XQC converter suite was not rerun.

Not verified: Windows installer execution (PowerShell unavailable in build environment), real Handy microphone/hotkey, live Codex queue or WSL target, browser rendering, remote file synchronization. External OpenClaw workspace policy files named in REPO_POLICY_POINTER.md were unavailable; no remote repo was modified. The live owner's repository must be updated with the installer.
