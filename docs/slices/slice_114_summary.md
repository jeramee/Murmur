# Slice 114 — Configurable Voice Command Presets

## Outcome

Implemented the first configuration and deterministic phrase-recognition layer for the approved Mentat Protocol v1 and Street Protocol presets. The Voice Desk can select either preset, edit its eight action phrases, restore preset defaults, and save the selection and overrides. The settings are persisted as `voice_commands.json` beside Murmur's existing per-user vocabulary file, following the existing `MURMUR_DATA_DIR` and installed-app data paths.

The recognition function accepts transcribed text and returns the unchanged input plus either a stable `action_id` or `None`. Matching ignores case, repeated surrounding whitespace, and surrounding punctuation; it requires the whole normalized phrase. Recognized actions remain identifiers only. This slice does not connect recognition to Handy audio capture, insert commands, control microphone lifecycle, or submit to an AI destination.

## Files changed

- `runtime/voice_commands.py` — approved defaults, validation, persisted selection/overrides, and exact-phrase recognition.
- `runtime/handy_bridge.py` — read/write configuration endpoints for the existing local Voice Desk bridge.
- `runtime/review/index.html`, `runtime/review/app.js`, `runtime/review/style.css` — compact preset/phrase settings panel.
- `tests/test_voice_commands.py` — defaults, stable identifiers, matching, rejection, validation, and restart persistence tests.
- `tests/test_voice_desk.py` — HTTP configuration persistence/validation and plain-text route regression coverage.
- `docs/voice-command-roadmap.md` — implemented versus planned status.
- `.gitignore` — excludes the local development voice-command settings file.
- `docs/slices/slice_114_summary.md` — this record.

The README and its approved manifesto/protocol tables were not modified. No bridge route meaning, Handy behavior, Codex delivery, or microphone behavior was changed.

## Verification

- Targeted: `python -m unittest discover -s tests -p test_voice_commands.py -v` — **PASS**, 4 tests, exit code 0.
- Regression: `python -m unittest discover -s tests -p test_voice_desk.py -v` — **PASS**, 6 tests, exit code 0. Covers existing Voice Desk assets/translation, ordinary `murmur-plain` text preservation for `Swarm the city map.`, settings API persistence, and invalid phrase rejection.

No tests send desktop keystrokes or access a microphone. No actual Voice Desk browser session, overlay, live Handy command recognition, action execution, or Codex delivery was exercised.

## Limitations and next target

Only the two approved presets are selectable; phrase edits are supported, but adding user-created presets/action mappings is not. The phrase recognizer is a deterministic function, not connected to the transcription stream. Commands for start, pause, resume, submit, stop, paragraph/section boundaries, and correction therefore have no operational effect. Existing push-to-talk and dictation remain unchanged.

Proposed Slice 115: integrate command recognition into the existing Handy transcription callback before text insertion, initially handling only non-consequential text-structure commands (paragraph and prompt-section boundaries) behind a clear configuration switch. Keep start/stop/pause/resume and submit phrases inert until their lifecycle and authorization handlers are separately implemented and tested.
