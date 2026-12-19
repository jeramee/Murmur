# Slice 117 — GitHub Publication Closure

## Result

Prepared the Murmur source repository for its first owner-approved public source-code push. Updated `README.md` so Mentat Protocol v1 and Street Protocol preset configuration and bridge-level text-boundary handling (`paragraph_break` and `new_prompt_section`) are accurately distinguished from planned and unverified capabilities. Verified all relative markdown links in `README.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`, `runtime/README.md`, and `docs/*.md`, and ran focused functional and regression tests.

Worktree remains unstaged. No commits, pushes, tags, binary releases, or deletions were performed.

## 1. Exact files changed

- `README.md` — updated spoken-command preset status and roadmap bullets to reflect implemented Mentat/Street configuration and bridge-level text-boundary handling while keeping live desktop acceptance, lifecycle actions, submission, always-on dictation, and plain-English preset marked as unverified/planned.
- `docs/slices/slice_117_summary.md` — this publication closure report.

## 2. Files intended for publication

- **Root documentation and licensing:** `README.md`, `LICENSE` (WTFPL v2), `THIRD_PARTY_NOTICES.md`, `CONTRIBUTING.md`, `.gitignore`.
- **Core runtime and DSL:** `runtime/murmur.py`, `runtime/xqc.py`, `runtime/integrations.py`, `runtime/handy_bridge.py`, `runtime/handy_control.py`, `runtime/voice_commands.py`, `runtime/intent_reference.py`, `runtime/untranslatable.py`, `runtime/apply_untranslatable_hook.py`, `runtime/murmur_mcp.py`, `runtime/murmur_skills.py`, `runtime/smoke_test.sh`, `runtime/README.md`, and `runtime/review/`.
- **Documentation, examples, references, and skills:** `docs/manifesto.md`, `docs/command-dictionary-v0.md`, `docs/syntax-spec-v0.md`, `docs/xqc-patch.md`, `docs/xqc-untranslatable-v0.9.3.md`, `docs/quick-start.md`, `docs/architecture.md`, `docs/configuration.md`, `docs/troubleshooting.md`, `docs/release-notes.md`, `docs/project-history.md`, `docs/murmur-intent-reference.md`, `docs/voice-command-roadmap.md`, `examples/`, `references/intent_reference.md`, and `skills/`.
- **Tests and build/install scripts:** `tests/` (`test_xqc.py`, `test_direct.py`, `test_handy_bridge.py`, `test_intent_reference.py`, `test_murmur_skills.py`, `test_slice106.py`, `test_untranslatable.py`, `test_v094_pipeline.py`–`test_v105_import.py`, `test_voice_commands.py`, `test_voice_desk.py`) and `deployment/Build_Murmur_106.ps1`, `deployment/Install_Murmur_106.ps1`, `deployment/Launch_Murmur_106.ps1`, `deployment/slice_106_portable_release.md`.

## 3. Files excluded from publication

Already excluded by `.gitignore` and kept on disk untouched:

- **Generated builds and staged third-party binaries:** `deployment/Handy_Murmur_099/`, `deployment/Murmur_Portable_106/`, `deployment/Murmur_Portable_106_20261217/`, `deployment/Murmur_Portable_115_20261218/`, `deployment/Murmur_XQC_RC_20261218/`, `*.exe`, `*.dll`, `*.pyd`, `*.gguf`.
- **Local activity archives, backups, and caches:** `artifacts/`, `backups/`, `runtime/__pycache__/`, `tests/__pycache__/`.
- **Local GABVS runtime and machine config:** `GABVS_Lite/`, `GABVS.bat`, `gabvs.json`, `README_XQC_v0.9.0_append.md`.
- **Personal user data:** `references/user_vocabulary.md`, `references/voice_commands.json` (if present), `.idea/workspace.xml`.

## 4. Remaining blockers

- **Public binary redistribution is blocked:** `deployment/Handy_Murmur_099/` contains Handy 0.10.3 executable/brand assets whose name, logo, icon, and brand assets are restricted by upstream (`cjpais/Handy`). Do not publish binary releases until upstream permission or compliant rebranding is completed.
- **Slice 116 live desktop acceptance is incomplete:** `deployment/Murmur_Portable_115_20261218` was built and probed on temporary port `17335` (`"New quadrant"` -> `\n\n`, `"New sector"` -> `\n\n---\n\n`), but installation to `C:\Users\User\AppData\Local\Programs\Murmur`, bridge startup on port `7335`, and owner-operated live microphone/paste acceptance have not been performed yet.

## 5. Actual test results

- `python -m unittest discover -s tests -p test_handy_bridge.py -k boundary_commands -v` — **PASS**, 1 test (4 preset/action subtests), exit code 0 (`0.577s`).
- `python -m unittest discover -s tests -p test_handy_bridge.py -v` — **PASS**, 11 tests (including optional MCP stdio round-trip), exit code 0 (`2.011s`).
- `python -m unittest discover -s tests -p test_voice_commands.py -v` — **PASS**, 4 tests, exit code 0 (`0.017s`).
- `python -m unittest discover -s tests -p test_voice_desk.py -v` — **PASS**, 6 tests, exit code 0 (`0.586s`).
- Markdown relative-link check across `README.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`, `runtime/README.md`, and `docs/*.md` — **PASS**, 0 broken relative links.

## 6. Third-party licensing findings

- **Murmur:** Root `LICENSE` is WTFPL v2; covers Murmur-authored code and docs only.
- **Handy (`cjpais/Handy`):** Code is MIT, but upstream restricts its name, logo, icon, and brand assets in unofficial distributions. Source publication that excludes Handy binaries/assets is clear; binary redistribution is blocked.
- **Speech/native runtime (`transcribe.dll`, `ggml*.dll`, Silero VAD):** MIT-licensed upstream components inside the excluded binary staging folder; not included in the source push.
- **xqcstack (`lucifertrj/xqcstack`) and murmur (`mouadja02/murmur`):** Attributed in `README.md` as upstream references/influences.
- **PyInstaller:** Build-time only (GPL v2 with bootloader exception / Apache 2.0), not bundled in source.

## 7. Git status and outstanding owner decisions

The worktree is unstaged with modified `.gitignore`, `README.md`, `runtime/README.md`, `runtime/xqc.py`, plus untracked runtime modules, docs, tests, skills, and deployment scripts.

**Ambiguous / tracked development files requiring owner decision before `git add` / `git commit`:**

1. **Tracked `.idea/` files and `output/test_note.md`:** `.idea/.gitignore`, `.idea/Murmur.iml`, `.idea/inspectionProfiles/profiles_settings.xml`, `.idea/misc.xml`, `.idea/modules.xml`, `.idea/vcs.xml`, and `output/test_note.md` are currently tracked in Git (`output/` is already in `.gitignore`). Recommend untracking them with `git rm --cached -r .idea output/test_note.md` and uncommenting `.idea/` in `.gitignore` (keeping local files on disk).
2. **Internal/legacy files:** Decide whether to publish or exclude `REPO_POLICY_POINTER.md` (references local `/home/jeramee/.openclaw/workspace/...` paths), `docs/handoffs/`, `docs/repair/`, `docs/slices/`, and legacy deployment scripts (`deployment/Deploy_Murmur_099.ps1`, `deployment/Inspect_Murmur_100A.ps1`, `deployment/Publish_Murmur_100A.ps1`).

## 8. Readiness for first public push

**Source repository: READY for owner review and first public source push**, subject to the owner resolving the tracked `.idea/` + `output/test_note.md` untrack decision and choosing whether to include internal slice/handoff/legacy-script files.

**Binary/release publication: NOT READY** (blocked on Handy brand-asset clearance and Slice 116 live desktop acceptance).
