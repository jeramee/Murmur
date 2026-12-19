# Slice 108 — Dictation and XQC qualification

The native Handy integration uses the existing OpenAI-compatible `/v1/chat/completions` contract and selects processing through the model ID. `murmur-plain` returns the single raw user transcript unchanged; processed model IDs continue to call their existing XQC/reference transformations. The deterministic bridge test uses `Swarm the city map.` to verify a valid plain response and confirms the direct route follows its existing translator output. Existing tests cover vocabulary precedence/persistence, route behavior, HTTP validation, optional AI dependency errors, and mocked text/Codex boundaries.

These checks do not accept microphone transcription, overlays, global hotkeys, desktop insertion, or live XQC processing in Handy. AI mode requires its configured external endpoint; deterministic local tests do not establish external model availability.
