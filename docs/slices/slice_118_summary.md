# Slice 118 — Murmur User Guide and README Quick Start

## Result

Added a concise Quick Start section near the top of `README.md` with a prominent link to the new `docs/user-guide.md`. Verified live Handy shortcut configuration, XQC translation mode, insertion behavior, and indicator assets before documenting them. Preserved the Slice 117 publication cleanup, approved manifesto, protocol tables, upstream attribution, and third-party notices.

## 1. Files changed

- `README.md` — added `## Quick Start` after the manifesto/introduction, linked `docs/user-guide.md`, and added `User guide` under `## Documentation`.
- `docs/user-guide.md` — created full user guide covering installation/startup, `Ctrl+Shift+Space` workflow, ordinary dictation vs. XQC translation, translation mode selection, verified `murmur-direct` example, floating indicator states, output insertion, stopping/canceling, troubleshooting, and limitations.
- `docs/slices/slice_118_summary.md` — this slice summary.

## 2. Verified live shortcut, XQC mode, and indicator behavior

Inspected `C:\Users\User\AppData\Roaming\com.pais.handy\settings_store.json` (read-only):

- **Voice-to-prompt shortcut:** `Ctrl+Shift+Space` (`bindings.transcribe_with_post_process`).
- **Ordinary dictation shortcut:** `Ctrl+Space` (`bindings.transcribe`, no post-processing).
- **Cancel shortcut:** `Esc` (`bindings.cancel`).
- **Activation mode:** `shortcut_activation: "hold_or_toggle"` with `hold_threshold_ms: 300` (quick tap toggles start/stop; hold >= 300 ms records while held and stops on release).
- **Post-processing route:** `post_process_enabled: true`, `post_process_provider_id: "custom"` (`http://127.0.0.1:7335/v1`), `post_process_models.custom: "murmur-direct"`, `post_process_selected_prompt_id: "murmur-local-output"` (`${output}`).
- **Insertion:** Automatic via `paste_method: "ctrl_v"` (`clipboard_handling: "dont_modify"`, `auto_submit: false`).
- **Overlay / indicator:** `overlay_position: "bottom"`, `overlay_style: "live"`. Optional `runtime/handy_control.py` renders status text (`Murmur armed`, `Raw pass-through`, `Bridge offline`) with `#a8ef93` green for `Prepared — returned to client` and `Codex queue accepted; execution unconfirmed`.

## 3. Green floating-indicator artwork limitation

- Inspected `deployment/Handy_Murmur_099/resources/` and `C:\Users\User\AppData\Local\Programs\Murmur\Handy\resources/`: only upstream pink Handy `.png` icons (`handy.png`, `recording.png`, `transcribing.png`, `tray_*.png`) are present.
- Handy's live floating overlay is rendered dynamically by the compiled `handy.exe` / WebView2 application while recording/transcribing, and no green indicator source asset or owner screenshot file was present in the repository or conversation context.
- Per policy, the pink Handy icons were **not** substituted or recolored. `docs/user-guide.md` notes that the green indicator image under `docs/images/` is pending the owner's supplied screenshot.

## 4. Documentation checks

- Relative markdown link check across `README.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md`, `runtime/README.md`, and `docs/*.md`: **PASS** — checked 22 relative links across 18 files, `broken=0`.
- Verified `murmur-direct` example output directly via `runtime/handy_bridge.py:translate(..., 'direct')`.

## 5. Remaining publication blockers

- Unchanged from Slice 117: public binary redistribution remains blocked on Handy brand-asset clearance (`THIRD_PARTY_NOTICES.md`), Slice 116 live desktop acceptance remains pending, and tracked `.idea/` + `output/test_note.md` untrack decisions remain with the owner.
- Green floating-indicator screenshot under `docs/images/` awaits the owner's supplied image file.
