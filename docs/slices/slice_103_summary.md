# Slice 103 — Personal vocabulary update

Adds `python runtime/intent_reference.py update "expression" "new meaning"` and optional `--context "CAD"`.

Only an existing, uniquely matching personal definition is updated. Missing entries return `Not present`; duplicate matches produce an error without writing. An unchanged meaning returns `Already present`. Original expression spelling, context spelling, line endings, and unrelated file content are retained. Shared reference files are never modified.

No changes to Handy, hotkeys, Codex integration, or GABVS. GABVS repair remains deferred.

## Tests
Targeted: `python -m unittest discover -s tests -p test_v103_update.py -v`
Regressions: `python -m unittest discover -s tests -p test_v102_listing.py -v` and `python -m unittest discover -s tests -p test_v101_vocabulary.py -v`.
