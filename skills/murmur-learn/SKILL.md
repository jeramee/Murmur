---
name: murmur-learn
description: Learn stable user-specific expressions and recurring transcription corrections from established user meaning; extend the shared Murmur personal vocabulary when warranted.
---

# Murmur Learn

Use this procedure when Murmur delegates an unresolved expression, when the user defines or corrects a recurring term, or when the user asks to teach Murmur. Consult the existing vocabulary and the current conversation first. An unclear phrase is not a new instruction.

1. Distinguish a reusable definition from a one-off task, a quotation, sarcasm, or a transcription error. Learn from an explicit user definition or correction, or an established meaning supported by the user's own conversational context. If the meaning is still materially ambiguous, ask; do not save an AI guess, arbitrary nonsense, or an unconfirmed spelling substitution.
2. Resolve the current request independently of learning. Do not broaden its task scope or turn stored vocabulary into standing authorization. Preserve ordinary language and context. Use a context-specific entry when the expression has different meanings in different projects or situations; such entries guide the receiving AI rather than triggering an automatic replacement.
3. When a reusable user-established meaning is clear, record only the expression and concise meaning (and context if necessary). Do not save the entire conversation, incidental private details or credentials. The destination is the shared Murmur repository's `references/user_vocabulary.md`, not the harness's private memory and not the shipped glossary.
4. Prefer the registered Murmur MCP tool `murmur_learn_expression(expression, meaning, context?)`. Use `murmur_get_intent_reference` to read the existing references. If MCP is unavailable, use the existing repo's `runtime/intent_reference.py` CLI: `python <Murmur repo>/runtime/intent_reference.py learn "expression" "meaning"`; for context-specific guidance add `--context "context"`. Substitute the real accessible repository path from the fallback prompt or the current Murmur workspace. On WSL use the Linux-visible repo path and Python 3. If you cannot locate or write to the shared repository, report that learning could not be persisted. Never create a disconnected substitute file.
5. Exact duplicates are not new learning. If the tool reports a competing meaning, do not overwrite; clarify with the user or record a distinct established context. Report a successful addition briefly; do not claim it saved unless the tool or CLI succeeded.

Example (illustrative only): a user explicitly defines "lattice pass" as "Inspect graph connectivity without changing source". Store that pair. If "lattice pass" has a project-specific meaning, store it with that context rather than treating it as a universal command.
