# Slice 110 — Dictation pipeline qualification

## Inspected files and current integration

Inspected the repository policy pointer, Slice 109 summary, `runtime/handy_bridge.py`, `runtime/handy_control.py`, `runtime/xqc.py`, `runtime/intent_reference.py`, `runtime/review/app.js`, packaged Handy defaults, and the bridge, direct, vocabulary, and control tests. Handy owns microphone capture and insertion into the focused application. Its existing request contract is local OpenAI-compatible `POST /v1/chat/completions`; the request's `model` field selects the route. The bridge's seven advertised model IDs include `murmur-plain` and `murmur-direct`. The optional Voice Desk uses the same bridge response, then its own explicit copy-to-clipboard action.

The packaged Handy defaults identify the normal `transcribe` shortcut, but they do not specify the owner's selected post-processing model. The live bridge's `/control/status` was idle, so the active Handy route could not be inferred. The live read-only model probe returned all seven routes.

## Defect repaired

The Slice 109 queue result changed the bridge control status to `accepted`, but `runtime/handy_control.py` only mapped the legacy `queued` value. A baseline control test also used an unconfigured `MagicMock` for the new delivery result, which made the HTTP response un-serializable. Added an `accepted` display/color mapping while retaining `queued`, and made the test mock return the existing delivery result contract. Added a deterministic failed-processing check to confirm the request reports an error state instead of a success state. The pre-edit source and test copies are in the evidence package.

No changes were needed to transcription routing, XQC transforms, personal vocabulary behavior, or text delivery. The bridge returns a successful processed completion to its HTTP client; Handy's native focused-app insertion remains outside this repository's mocked boundary. `Swarm the city map.` is checked against both the raw `murmur-plain` contract and the existing direct translator result. Personal vocabulary persistence/precedence and ordinary dictation independence from Codex are exercised by existing tests.

## Tests

Baseline before the repair: `test_handy_bridge.py` passed 8 tests, `test_v096_learning.py` passed 5, and `test_direct.py` passed 9. `test_v097_control.py` exposed the serialization error described above.

After the repair:

- Targeted: `python -m unittest discover -s tests -p test_v097_control.py -k review_and_queue -v` — 1 passed.
- Regression bundle: `test_handy_bridge.py`, `test_v097_control.py`, `test_v096_learning.py`, and `test_direct.py` — 28 passed.
- The full control suite alone passed 6 tests, including failed processing reporting.

## Owner-operated live acceptance

Keep the already-running Handy and MurmurBridge instances running; do not reinstall or restart them for this check. In Handy, note the currently selected Murmur post-processing model and keep existing vocabulary/settings unchanged. Focus a plain text editor, use the owner's existing Handy transcription shortcut, and dictate `Swarm the city map.`. Confirm the recognized text is inserted into the intended editor. Repeat using the existing processed Murmur route and confirm the returned text reflects that route without changing the intended request. If the owner has an established personal-vocabulary correction, dictate that phrase and confirm its existing meaning is respected. Check the Voice Desk/control status for the request outcome. Do not select `murmur-codex` for this dictation check; direct Codex delivery is a separate route.

**UNVERIFIED:** live microphone capture, overlay behavior, global shortcut interaction, focused-application text insertion, and Codex session execution. Automated tests use loopback HTTP and mocked delivery boundaries only; they send no desktop keystrokes and submit nothing to a live Codex session.
