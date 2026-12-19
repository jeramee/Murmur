# Slice 113 — Voice roadmap and GitHub publication preparation

## Current checkpoint

The approved README was found in `C:\Users\User\Downloads\Murmur_README_voice_roadmap.md`. It was copied directly over the repository README. `fc /b` reported no differences immediately after copying. The exact voice-roadmap block supplied by the owner was then added under the existing planned-development section. The approved file itself was not edited or rewritten.

Before replacement, the prior repository README was preserved at `backups/README_before_publication.md`; byte comparison with the original repository README returned “no differences.” No files were deleted. No application binaries were rebuilt or changed, and no Git add/commit/push or publication was performed.

## Files changed for Slice 113

- `README.md` — installed from the approved download and added the owner-provided “Voice command development roadmap” section and relative link.
- `.gitignore` — added exclusions for local review artifacts, backups, generated Windows distributions, staged Handy binaries, GABVS Lite, generated output/build directories, temporary files, and the historical README patch-append artifact.
- `docs/voice-command-roadmap.md` — added the approved Mentat and Street mappings, planned behavior, implementation status, and safety requirements.
- `docs/slices/slice_113_summary.md` — this summary.
- `backups/README_before_publication.md` — ordinary local backup of the README before replacement; excluded from publication.

## Roadmap link and approved protocols

README includes the exact owner-provided section and link:

`[Voice Command Roadmap — Mentat and Street Protocols](docs/voice-command-roadmap.md)`

The relative target exists. The approved README already contained both protocol tables, and they were preserved by the direct copy. The roadmap also includes both approved tables for its own complete specification. Both are marked planned, configurable presets; they are not implemented and are not hard-coded limits.

## Publication inventory

Appropriate source candidates: runtime Python/UI source, tests, documentation, examples, skills, public intent reference, root license, third-party notices, configuration examples, and useful PowerShell build/install/launch scripts.

Local/excluded: `artifacts/`, `backups/`, `deployment/Murmur_Portable_106/`, `deployment/Murmur_Portable_106_20261217/`, `deployment/Murmur_XQC_RC_20261218/`, `deployment/Handy_Murmur_099/`, root `output/`, `GABVS_Lite/`, its local launcher/config, `New_Build/`, compiled binary/native model formats, patch archives, activity ZIPs, and temporary files. These files remain on disk. The build/install scripts remain includable; `.gitignore` does not ignore all of `deployment/`.

Tracked-file review: `git ls-files` reports the original tracked prototype files and also tracks `.idea/` configuration and `output/test_note.md`. `.gitignore` cannot untrack them. They were not removed from the index; the owner should decide whether those already tracked IDE/output files belong in the public history. Current `git status --short` is recorded with the final review evidence. Pre-existing worktree changes, including `runtime/xqc.py` and other untracked files, were not authored by this slice and remain untouched.

## Attribution and licensing

The approved README prominently acknowledges and links to [Handy](https://github.com/cjpais/Handy), [xqcstack](https://github.com/lucifertrj/xqcstack), and the separate [mouadja02/murmur](https://github.com/mouadja02/murmur) project. Existing third-party notices and root WTFPL v2 license were inspected and preserved. The existing notices identify Handy's upstream code license and the separate brand-asset restriction. Bundled Handy marks/assets remain an unresolved redistribution decision; source code licensing alone does not establish rights for every asset or executable. The existing candidate is not approved for public binary distribution pending that decision.

## Implementation status

- Handy capture/transcription, existing push-to-talk, bridge routes, XQC transformations, and text response: implemented; bridge behavior is covered by tests. Prior owner acceptance reported dictation, transformation, and desktop insertion working in the installed setup; this slice did not re-test live desktop behavior.
- Voice Desk review and local assets: implemented and covered by the focused Voice Desk test. Full host overlay/desktop behavior was not exercised in this slice.
- Optional Codex CLI queue route: implemented behind explicit `--codex-thread` configuration and covered by mocked transport tests. CLI acceptance is not execution; live session execution remains unverified.
- Continuous dictation, configurable spoken-command presets/user phrases, pause/resume versus stop, paragraph/section commands, correction mode, command recognition before insertion, guarded spoken submission, and harness discovery: planned only.
- Other harness delivery: future/experimental; no new adapter is claimed or added.

## Tests and checks

- Focused: `python -m unittest discover -s tests -p test_voice_desk.py -v` — **3 passed**, exit 0.
- Related regression bundle: `python -m unittest discover -s tests -p test_handy_bridge.py -v` — **8 passed**, exit 0; and `python -m unittest discover -s tests -p test_direct.py -v` — **9 passed**, exit 0.
- README install: `copy /b C:\Users\User\Downloads\Murmur_README_voice_roadmap.md README.md` — 1 file copied, exit 0; immediate `fc /b` — no differences, exit 0. The later README difference is exactly the explicitly requested section.
- `.gitignore`: `git check-ignore --no-index -v` confirmed local artifacts/backups/distributions/staged Handy/GABVS/temp samples are ignored and representative runtime source, tests, docs, and deployment scripts are not excluded. Exact output is in publication evidence.
- No tests failed. No live microphone, overlay, text insertion, Codex session delivery/execution, or release behavior was tested by this slice.

## Unresolved issues and next slice

1. Owner review is still needed for already tracked `.idea/` and `output/test_note.md` files before any GitHub publication.
2. Resolve Handy brand-asset redistribution via applicable permission or an owner-approved compliant packaging/rebranding plan.
3. Confirm whether an untracked historical patch-append document should remain local; it is now ignored and retained.
4. Confirm final public-release acceptance and model-download/user-data documentation.

**Proposed Slice 114:** implement configurable spoken-command presets and command recognition through the existing Handy capture and Voice Desk path. Preserve push-to-talk. Start with explicit start/pause/resume/stop and paragraph/section/correction actions; require confident recognition and explicit submission to prevent accidental delivery. Keep Codex CLI optional and verify queue acceptance separately from execution. Do not begin until separately authorized.
