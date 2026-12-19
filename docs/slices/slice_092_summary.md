# Slice 092 — Reference-assisted intent resolution (initial increment)

Baseline: owner source archive plus delivered v0.9.1 patch. Existing XQC translation takes precedence. When compact conversion retains input, consult references/intent_reference.md for a whole-expression match. Edit entries as `- expression => intended meaning`; changes are read on the next request. Conflicting or missing references retain the original. Speech, skills, direct and targeted Codex use the same lookup. Engineering Mode displays resolution status and available vocabulary hints. No automatic external model calls. Existing explicit AI mode remains unchanged.

Limitations: exact matching only; no fuzzy matching, conversational/project context retrieval or semantic fallback yet. An unresolved status means local rules did not resolve the text, not that ordinary speech is invalid. Reference meanings can themselves require target clarification. Windows installer and browser rendering not tested; external workspace policy files unavailable. Live Codex delivery not tested.

Tests: 6 focused passed; direct 8 passed; Voice Desk 3 passed; bridge/MCP 6 passed, 1 optional SDK test skipped. Total 23 passed, 1 skipped.
