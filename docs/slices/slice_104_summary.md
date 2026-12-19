# Slice 104 — Personal vocabulary export

Adds `python runtime/intent_reference.py export "C:\\path\\to\\vocabulary.md"`.

Exports the existing personal vocabulary Markdown **verbatim** (including header, entries, contexts, and original line endings) to a new file. Does not export shipped reference files or modify the source. Refuses to overwrite an existing destination or export onto the source itself. If the personal vocabulary file is absent, run `init` first.

No new dependencies; Handy controls, hotkeys, Codex integration, and GABVS are unchanged. GABVS repair remains deferred.

## Verification

Targeted: `python -m unittest discover -s tests -p test_v104_export.py -v`

Regressions: `python -m unittest discover -s tests -p test_v103_update.py -v` and `python -m unittest discover -s tests -p test_v102_listing.py -v`.
