# Murmur User Guide

Murmur combines a modified [Handy](https://github.com/cjpais/Handy) desktop speech-to-text client with a local Python bridge (`http://127.0.0.1:7335/v1`) and the XQC intent translator. You can use it for ordinary dictation or to turn informal speech and slang into structured prompts for AI coding tools.

## 1. Installation and startup

For Windows portable installation, folder layout, and removal steps, see [Windows quick start](quick-start.md).

In short:

1. Launch the installed release with `Launch_Murmur_106.ps1`, which starts `MurmurBridge.exe` on `http://127.0.0.1:7335` (if not already running) and then starts `handy.exe`.
2. In Handy's settings, ensure a Whisper transcription model is selected/downloaded and that post-processing points to the local bridge (`http://127.0.0.1:7335/v1`).

## 2. The `Ctrl+Shift+Space` voice-to-prompt workflow

In the verified live configuration (`settings_store.json`):

1. **Focus your target input field** (an editor, terminal, or AI chat box).
2. **Invoke `Ctrl+Shift+Space`** (`transcribe_with_post_process`).
   - **Activation mode:** `hold_or_toggle` with a `300 ms` hold threshold.
   - **Tap and release (< 300 ms):** Press once to start recording, speak, and press `Ctrl+Shift+Space` again to stop and translate.
   - **Press and hold (>= 300 ms):** Hold while speaking and release to stop and translate.
3. **Speak naturally**, including informal phrasing, gaming slang, or spoken corrections.
4. **Automatic insertion:** Handy sends the raw transcript (`murmur-local-output` prompt `${output}`) to `http://127.0.0.1:7335/v1/chat/completions` using the configured model (`murmur-direct`), then automatically pastes the returned text into your focused field via `Ctrl+V`. `auto_submit` is `false`, so Murmur does **not** press `Enter` for you.

## 3. Ordinary dictation vs. XQC translation

Handy provides two distinct keyboard shortcuts in the verified configuration:

| Shortcut | Handy binding | Behavior |
|---|---|---|
| `Ctrl+Space` | `transcribe` | **Ordinary dictation.** Transcribes speech and inserts it directly without sending it to the Murmur XQC bridge. |
| `Ctrl+Shift+Space` | `transcribe_with_post_process` | **XQC voice-to-prompt.** Transcribes speech, sends it to the local Murmur bridge (`murmur-direct` by default), and inserts the translated prompt. |

## 4. Selecting translation modes

In Handy's Custom post-processing provider settings (`http://127.0.0.1:7335/v1`), you can select any model advertised by `MurmurBridge`:

- `murmur-direct` — default voice-to-prompt mode; resolves supported slang, spoken corrections, and personal vocabulary into structured instructions, and wraps unresolved/ambiguous expressions with reference hints.
- `murmur-plain` — passes recognized text through unchanged via the bridge contract (still honoring configured Slice 115 boundary phrases).
- `murmur-speech` — long-form speech preparation mode.
- `murmur-distill` — local contextual intent distillation.
- `murmur-slang` — XQC slang-to-prompt translation.
- `murmur-murmur` — structured `.murmur.md` workflow preparation.
- `murmur-skills` — applies matching Murmur skill context.
- `murmur-codex` — optional Codex CLI queue delivery (advertised only when the bridge is started with `--codex-thread`).

See [Configuration reference](configuration.md) for bridge CLI flags and environment variables.

## 5. Example informal speech and structured prompts

When `murmur-direct` is selected, supported slang and spoken corrections are translated into direct instructions. For example:

**Spoken input:**

> Swarm it on the map. Mega cook the cars. Scratch that. Lock in on gameplay.

**Translated output (`murmur-direct`):**

```text
Parallelize independent work on the map where useful; coordinate results. Prioritize gameplay.
Withdrawn instructions (do not execute): Apply substantial development effort on the cars.
```

> **Note:** Not every slang expression or colloquialism is guaranteed to be interpreted. Unrecognized or context-dependent phrases are preserved as-is or wrapped with reference context for the receiving AI tool rather than guessed silently.

## 6. Floating indicator and verified states

Handy's live overlay (`overlay_position: "bottom"`, `overlay_style: "live"`) appears near the bottom of the screen while recording and transcribing.

- **Green floating indicator artwork:** Pending the owner-supplied screenshot (to be saved under `docs/images/`). The bundled `deployment/Handy_Murmur_099/resources/` folder contains only upstream pink Handy icons (`recording.png`, `transcribing.png`, `handy.png`), which are not substituted here.
- **Optional Murmur control window (`--open-control`):** `runtime/handy_control.py` provides an always-on-top status panel showing:
  - `Murmur armed` / `Raw pass-through` / `Bridge offline`
  - Last bridge result, highlighted in green (`#a8ef93`) when `Prepared — returned to client` or `Codex queue accepted; execution unconfirmed`

## 7. Stopping and canceling

- **Cancel mid-recording:** Press `Esc` (`cancel` binding) to abort the current recording without transcribing or pasting.
- **Stop and insert (toggle mode):** Press `Ctrl+Shift+Space` (or `Ctrl+Space`) a second time.
- **Exit Handy:** Right-click the Handy tray icon and choose **Quit** (or **Exit**).

## 8. Keyboard-driven translation vs. spoken voice commands

Keep these two capabilities distinct:

- **Working today (keyboard-driven):** Pressing `Ctrl+Space` or `Ctrl+Shift+Space` to record, translate via `murmur-direct`, and paste into a focused field.
- **Planned or unverified (spoken commands):** Mentat Protocol and Street Protocol preset selection, phrase editing, and bridge-level `paragraph_break` / `new_prompt_section` responses are implemented in code and tested against bridge HTTP fixtures, **but live desktop insertion of spoken boundary commands is not yet owner-verified**. Spoken lifecycle and submission commands (`start`, `pause`, `resume`, `stop`, `correction`, `submit`) remain **planned and inactive**.

See the [Voice Command Roadmap](voice-command-roadmap.md) for the full Mentat and Street protocol tables and status.

## 9. Troubleshooting and current limitations

For detailed diagnostics, see [Troubleshooting](troubleshooting.md). Common checks:

- **Nothing translates on `Ctrl+Shift+Space`:** Confirm `MurmurBridge.exe` is listening on `http://127.0.0.1:7335` and `post_process_enabled` is enabled in Handy with provider `Custom` (`http://127.0.0.1:7335/v1`) and model `murmur-direct`.
- **First-use delay or missing transcription:** Handy may need to download its Whisper model on first run.
- **Current limitations:**
  - The modified Handy build is tied to upstream Handy `0.10.3`; do not overwrite it with a newer upstream release.
  - Binary redistribution of the packaged Handy executable and brand assets is blocked pending upstream permission or rebranding (see [Third-party notices](../THIRD_PARTY_NOTICES.md)).
  - Spoken Mentat/Street lifecycle, correction, and AI auto-submission commands are not active; `auto_submit` is `false`.
