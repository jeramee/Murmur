# Slice 082 — Murmur Skills

**Release:** XQC v0.8.2, December 16, 2026

## Scope

Add portable, original Markdown procedures inspired by the supplied xqcstack archive and the approved pre-v0.9 research. Keep Handy responsible for speech recognition. Keep Python responsible for translation. Do not add another orchestration engine, require Prompt-Rig, or change the original DSL or XQC translation modes. No third-party source or skill text has been copied. Reference: https://github.com/lucifertrj/xqcstack (MIT).

## Implemented

Eight Agent Skills-style documents under `skills/<name>/SKILL.md`: swarm, cook, rotify, narrate, verdict, recalibrate, receipts, distill. Each contains YAML frontmatter and a short task-specific procedure. The Python `runtime/murmur_skills.py` reads the documents, prepares the existing speech-mode prompt, and appends only selected procedures. Automatic selection is deliberately narrow: it uses the current intent section rather than withdrawn actions, and defers ambiguous corrections, quotations, recorded dialogue, questions, negation, and literal uses to the recipient. Explicit skill selection is available through Python and MCP. This is procedural guidance, not independent semantic resolution of every numbered verdict or walkthrough.

`runtime/handy_bridge.py` advertises the additional `murmur-skills` model identifier. Existing model IDs remain unchanged. `runtime/murmur_mcp.py` retains `murmur_translate` and adds `murmur_list_skills`, `murmur_get_skill`, and `murmur_prepare`. No new dependencies beyond the previously optional MCP SDK. No external AI request is made in the skills mode. The existing explicit AI mode remains available via MCP.

## Operational use

Stop the old bridge with Ctrl+C before running the v0.8.2 installer with `-StartHandyBridge`. The installer applies the focused patch, appends the README announcement if absent, runs the new tests and the bridge regression, then starts the service. Existing Python and Handy installations are retained. No pip reinstall.

In Handy use the existing custom provider and change only the post-processing model to `murmur-skills` (refresh model discovery if necessary). Base URL `http://127.0.0.1:7335/v1`, post-processing template `${output}`, plain-text response. Existing `murmur-speech` remains available. The bridge is not a speech recognizer or model server; model IDs identify conversion modes.

Dictation examples:

- `Swarm it on the city map. Show receipts.` — scoped parallel work and reporting procedures.
- `Review the variants. Bonk one is garbage. Two is mid. Three, absolute cinema. Keep the original three.` — existing speech interpretation plus variant-review procedure; recipient resolves the item-specific judgments.
- `Narrate it. The login button does not respond. The menu is janky.` — walkthrough procedure plus original observations.
- `Mega cook the cars. Actually, forget the cars. Lock in on gameplay.` — vehicle instruction withdrawn; no cook procedure activated.

MCP clients can call `murmur_prepare` with text and optional `skills` (list of names). Omit `skills` for conservative automatic selection; pass an empty list for speech-only output. `murmur_get_skill` returns full portable Markdown. To use native Agent Skills support, copy the desired directories using the host's documented skill installation mechanism; no host settings are silently modified.

## Verification and limitations

Build baseline: supplied Murmur repository ZIP (v0.7 text implementation) plus delivered v0.8.1 patch; actual owner-side v0.8.1 tests passed. New test suite: 8 passed, 1 skipped (MCP SDK unavailable here). Related bridge regression: 6 passed, 1 skipped for the same reason. Real HTTP calls used local ephemeral ports. MCP tool functions tested directly; actual new MCP protocol calls, installed Handy voice operation, and Windows installer execution remain pending. Owner's Windows SDK was installed in slice 081; the installer runs the protocol cases using it. No tests of unchanged original DSL were repeated. Workspace-level policy documents referenced in REPO_POLICY_POINTER.md were unavailable. No remote changes.

## Next scope

v0.8.3: item-specific verdicts and narration extraction, based on actual dictation examples. Then v0.9: selected TypeScript/JavaScript overlay adaptation with Python translation and Handy capture. No new overlay source archive was available in this turn; no claim is made that an external overlay was built. Keep existing voice configuration intact and retain direct Handy operation as an alternative to the overlay.
