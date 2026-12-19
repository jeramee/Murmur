# Slice 101 — Personal vocabulary removal

Slice 096 already implemented personal vocabulary learning. Slice 101 adds explicit removal without altering shipped references.

- `python runtime/intent_reference.py forget "expression"` removes the matching exact personal entry.
- `python runtime/intent_reference.py forget "expression" --context "CAD"` removes the selected contextual entry only.
- Missing entries are no-ops; no automatic removal, GABVS changes, new dependencies or Handy hotkey changes.
- The installer checks the uploaded baseline before replacing the source.

Tests: `python -m unittest discover -s tests -p test_v101_vocabulary.py -v` and `python -m unittest discover -s tests -p test_v096_learning.py -v`.
