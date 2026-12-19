# Slice 102 — List personal vocabulary

Adds a read-only `list` command to the existing personal vocabulary CLI.

Run `python runtime/intent_reference.py list` to show only well-formed personal exact and contextual definitions, in file order. Headers, comments, and shared references are omitted. If the personal file is absent or has no entries, prints `No personal vocabulary entries`.

No changes to learn/forget semantics, Handy controls, bridge, Codex routing, or GABVS. GABVS repair remains deferred.

## Verification
Targeted: `python -m unittest discover -s tests -p test_v102_listing.py -v`
Regression: `python -m unittest discover -s tests -p 'test_v10[12]*.py' -v` (run separately on Windows PowerShell if glob handling differs).
