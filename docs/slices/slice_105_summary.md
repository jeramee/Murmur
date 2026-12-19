# Slice 105 — Personal vocabulary import

`python runtime/intent_reference.py import "D:\\eMachination_Backups\\Murmur\\personal_vocabulary.md"`

Merge exact and contextual definitions from the Markdown export created by Slice 104. Existing entries remain unchanged. Repeated imports add nothing. If a definition conflicts, the entire import is rejected without changing the active vocabulary. A missing active vocabulary file is created only when new entries exist. Shipped references are not modified.

No new dependencies or changes to Handy controls, hotkeys, Codex integration, or GABVS. GABVS repair remains deferred.

Tests: `python -m unittest discover -s tests -p test_v105_import.py -v` and `python -m unittest discover -s tests -p test_v104_export.py -v`.
