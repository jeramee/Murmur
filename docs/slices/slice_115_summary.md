# Slice 115 — Spoken Commands and Text Boundaries

## Result

Connected Slice 114's `VoiceCommandSettings.recognize()` to the existing Handy post-processing response path in `runtime/handy_bridge.py`. `HandyHandler.do_POST()` passes the configured recognizer into `complete()`. For non-review, non-bypass, non-Codex requests, `complete()` checks the raw user transcript before XQC translation. It consumes only `paragraph_break` and `new_prompt_section`; all other action identifiers remain inert and continue through the selected existing processing route.

The paragraph action returns `\n\n`. The prompt-section action returns `\n\n---\n\n`, using a Markdown horizontal rule surrounded by blank lines as the smallest plain-text section separator. Handy receives these values in the same Chat Completions response field it already uses for post-processing text insertion.

## Files changed

- `runtime/handy_bridge.py` — command interception and plain-text boundary results before normal route processing.
- `tests/test_handy_bridge.py` — HTTP tests for the real bridge response path using a fixture server and temporary configuration.
- `docs/voice-command-roadmap.md` — updated implemented/planned status and boundary representation.
- `docs/slices/slice_115_summary.md` — this summary.

The README, approved protocol tables, Slice 114 recognizer/settings implementation, Handy installation, bridge process, and delivery configuration were not modified. No GABVS work was performed.

## Tests

- Targeted: `python -m unittest discover -s tests -p test_handy_bridge.py -k boundary_commands -v` — **PASS**, 1 test with 4 preset/action subtests, exit code 0.
- Regression: `python -m unittest discover -s tests -p test_handy_bridge.py -v` — **PASS**, 11 tests, exit code 0. This included the existing bridge routes, raw/processed dictation, MCP round-trip (optional SDK was available), custom phrases, incidental speech, and inert action identifiers.

The tests exercise HTTP requests and returned response content through a fixture instance of the same bridge handler. They do not send desktop keystrokes. Actual Handy insertion into a focused application, microphone capture, and visual rendering of the section separator are **UNVERIFIED**.

## Behavior checks

- Both approved presets map their boundary phrases to the stable action IDs and the bridge consumes them rather than returning the spoken phrase.
- A user-customized paragraph phrase is consumed.
- Normal plain dictation remains unchanged; nonmatching ordinary sentences continue through the existing selected route.
- Start, pause, resume, stop, correction, and submit phrases do not change bridge control state or invoke Codex queue delivery.
- Voice Desk review requests, bridge bypass mode, and `murmur-codex` requests are excluded from spoken-boundary handling.

## Limitations and next target

Boundary behavior is implemented at the bridge response integration point, but only owner-operated testing can confirm how the installed Handy version pastes newline-only responses into the focused field. The new-section marker is plain Markdown `---`; downstream applications may render it differently. Lifecycle commands, correction mode, continuous capture, and spoken AI submission remain inactive.

Proposed Slice 116: owner-operated acceptance of both boundary commands in Handy and a focused text field, confirming paragraph spacing and the horizontal-rule section marker. Repair only insertion behavior demonstrated to be defective. Keep microphone lifecycle and AI submission commands inert until separately authorized and implemented.
