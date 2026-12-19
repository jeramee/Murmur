# Slice 119 — Independent Review and GitHub Source-Publication Closure

## Result

Completed independent review of the GitHub source-publication candidate against the ChatGPT review findings, repaired the source-only test defect in `tests/test_slice106.py`, clarified source-only execution vs. Windows portable binary packaging in `README.md` and `CONTRIBUTING.md`, sharpened the source-vs-binary distinction in `THIRD_PARTY_NOTICES.md`, fixed a stale documentation link in `runtime/README.md`, verified the targeted and regression tests, and rebuilt `artifacts/Murmur_GitHub_Source_Candidate_20261218.zip`.

Git state was not modified (no staging, commits, pushes, tags, or releases).

## 1. Exact files changed

- `tests/test_slice106.py` — guarded the `deployment/Murmur_Portable_106_20261217/Install_Murmur_106.ps1` byte-parity assertion with `if generated_installer.exists():` so the test passes in a clean source checkout where generated release folders are excluded.
- `README.md` — added a callout under `## Windows installation and portable distribution` distinguishing the public GitHub source repository (no prebuilt `.exe` binaries) from a compiled Windows release.
- `CONTRIBUTING.md` — added `## Running from source` listing exact runtime dependencies (Python 3 stdlib for XQC/bridge/Voice Desk/control panel, `PyYAML` for `runtime/murmur.py`, optional `mcp` SDK for `runtime/murmur_mcp.py`) and clarified that `deployment/Handy_Murmur_099` is excluded from the public source repo and must be supplied externally to run `Build_Murmur_106.ps1`.
- `THIRD_PARTY_NOTICES.md` — separated public source-repository publication (Murmur-authored files under WTFPL v2; no Handy binaries/source vendored) from Windows binary redistribution (blocked on Handy brand-asset clearance), added explicit notes for upstream references (`lucifertrj/xqcstack`, `mouadja02/murmur`), and listed non-vendored optional Python dependencies (`PyYAML`, `mcp`, `PyInstaller`).
- `runtime/README.md` — updated `[user guide](../docs/quick-start.md)` to link both `[user guide](../docs/user-guide.md)` and `[quick start](../docs/quick-start.md)`.
- `docs/slices/slice_119_summary.md` — this closure summary.

## 2. Source reproducibility findings

**What can be run/tested directly from the public source checkout alone:**
- XQC CLI (`python runtime/xqc.py`), local HTTP bridge + Voice Desk (`python runtime/handy_bridge.py`), and Tkinter control window (`python runtime/handy_control.py`): Python 3 standard library only.
- Murmur DSL (`python runtime/murmur.py`): requires `PyYAML`.
- Optional MCP server (`python runtime/murmur_mcp.py`): requires optional `mcp` SDK.
- Automated Python test suite (`python -m unittest discover -s tests`): runs without generated release artifacts; PowerShell checks skip automatically where PowerShell is unavailable.

**Missing source component (separate from documentation):**
- Modified Handy `0.10.3` desktop client source is **not** part of this repository, and the staged binary folder `deployment/Handy_Murmur_099/` is intentionally excluded from the GitHub source archive. Consequently, `deployment/Build_Murmur_106.ps1` cannot produce a bundled Handy portable folder from a clean GitHub clone unless the builder supplies a staged Handy directory via `-HandyRelease`.

## 3. Licensing and attribution findings

- **Public Python/Markdown/JS/PowerShell source tree:** Covered by root `LICENSE` (WTFPL v2). AST and text audit found no vendored source files or binaries from `cjpais/Handy`, `lucifertrj/xqcstack`, or `mouadja02/murmur` in the source candidate.
- **Windows binary redistribution (separate, remains blocked):** `deployment/Handy_Murmur_099/` (excluded from source) contains Handy `0.10.3` binaries and Handy-branded icons (`handy.png`, `recording.png`, `transcribing.png`, `tray_*.png`) whose upstream name/logo/icon assets are restricted. Do not publish binary releases until upstream permission or compliant rebranding is completed.
- **Owner confirmation item (non-blocking if accurate):** Confirm that no third-party code snippets requiring separate license headers were copied verbatim from `xqcstack` or `mouadja02/murmur` into `runtime/xqc.py` or `runtime/murmur.py`, and confirm whether the existing root WTFPL v2 license remains the intended license for the first public push.

## 4. Test results

### In-repository tests
- `python -m unittest discover -s tests -p test_slice106.py -v` — **PASS** (`5` tests, `0.849s`).
- `python -m unittest discover -s tests -p test_handy_bridge.py -v` — **PASS** (`11` tests, `2.028s`).
- `python -m unittest discover -s tests -p test_voice_desk.py -v` — **PASS** (`6` tests, `0.594s`).
- `python -m unittest discover -s tests -p test_voice_commands.py -v` — **PASS** (`4` tests, `0.016s`).
- `python -m unittest discover -s tests -p test_xqc.py -v` — **PASS** (`54` tests, `1.890s`).
- Relative markdown link check across `README.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`, `runtime/README.md`, and `docs/*.md` — **PASS** (`25` relative links across `18` files, `broken=0`).

### Extracted source-candidate verification
- Verified `tests/test_slice106.py` directly inside a clean temporary extraction of the rebuilt `artifacts/Murmur_GitHub_Source_Candidate_20261218.zip` (no `deployment/Murmur_Portable_*` present): **PASS** (`5` tests).

## 5. Non-blocking operational / cosmetic items

- Slice 116 live desktop acceptance of spoken text boundaries remains unconfirmed (operational acceptance, not a source-push blocker).
- Live end-to-end microphone-to-Codex CLI execution remains unconfirmed (operational acceptance, not a source-push blocker).
- Optional green floating-indicator screenshot under `docs/images/` is not yet supplied locally (non-blocking).
- `docs/murmur-intent-reference.md` retains two local workspace path references (`C:\000_OpenClawOwnedWorkspace\repos\Murmur`) left untouched to avoid breaking reference-path expectations; optional cleanup later.

## 6. Recommendation

**GO** for the first owner-approved public **source-only** GitHub push (once the owner stages and commits the reviewed worktree and confirms WTFPL v2 / no-copied-code provenance).

**NO-GO** for any **binary release** containing Handy assets until upstream branding clearance or rebranding is completed and Slice 116 live acceptance is verified.
