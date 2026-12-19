# Slice 081 — Handy-first voice integration and MCP entry point

Date: 2026-12-16. Scope: first additive implementation of the owner-approved pre-v0.9 direction. Preserve the original DSL, XQC interfaces and audio implementation (where installed). Do not make Prompt-Rig, a second dictation engine or a large desktop application prerequisites.

## Architecture

Handy owns microphone capture, push-to-talk, ASR, model lifetime and insertion. The local Python bridge consumes a completed transcript using existing `xqc.convert` modes. The optional MCP server exposes the same translation function to agents. The later overlay can use this interface rather than porting the converter to JavaScript. No code was copied from the other Murmur, Handy or xqcstack. Their interface and procedural concepts are references; applicable MIT attribution is required if their source is reused later.

The Handy bridge is a small Chat Completions-compatible text service, **not** an LLM or an MCP transport. Model IDs select deterministic modes; no model inference or external calls occur through this interface. The MCP adapter has an explicit `ai` mode using the existing configured semantic endpoint, which sends transcript text to that endpoint. The adapter is optional, and the ordinary bridge requires no third-party Python dependencies. Neither interface executes prepared prompts.

## Windows Handy connection

Start from the repository root: `python runtime/handy_bridge.py`. It listens locally at `http://127.0.0.1:7335/v1`. Keep it running while using Handy's post-processing shortcut. Stop with Ctrl+C. There is no autostart or change to Handy settings by the installer.

In Handy's post-processing settings, choose its custom OpenAI-compatible provider, set base URL to `http://127.0.0.1:7335/v1`, choose `murmur-speech` (refresh models if needed), and use a custom prompt containing exactly `${output}`. Disable structured output if offered. Leave API key empty, or use a nonsecret local placeholder if the UI requires a value. Do not paste an actual external provider key. Handy appends `/chat/completions` to the base URL. The raw placeholder is important because the service treats the user message as transcript text, not an instruction about how to translate. Other IDs: `murmur-plain`, `murmur-slang`, `murmur-distill`, `murmur-murmur`. Use normal Handy dictation for unchanged voice-to-text. Disable automatic submit if you want to review before sending.

The upstream implementation of these settings was inspected, but the owner's installed Handy version is not known. Exact settings labels may differ. The direct stdin/stdout transcription hook is documented for macOS/Linux only; this interface uses Handy's custom HTTP post-processing on Windows instead. No Handy configuration has been changed remotely. If post-processing fails, current upstream Handy can fall back to original dictation; confirm actual output before submitting.

Upstream references: https://github.com/cjpais/Handy/blob/main/src-tauri/src/actions.rs (`${output}` replacement), https://github.com/cjpais/Handy/blob/main/src-tauri/src/llm_client.rs (base URL, `/models`, `/chat/completions`), https://github.com/cjpais/Handy (hotkeys, transcription hook).

## MCP (optional)

Use the official Python SDK v1 maintenance API, documented at https://py.sdk.modelcontextprotocol.io/v1/. `python -m pip install "mcp>=1.28,<2"` enables it; the major-version range selects the documented API, not a custom integrity or pinning mechanism. The installer accepts `-EnableMcp` to opt into this dependency. Register a local stdio server in the chosen host using its native configuration, e.g. command = the Python executable with the SDK installed, args = `["C:\\000_OpenClawOwnedWorkspace\\repos\\Murmur\\runtime\\murmur_mcp.py"]`. The server exports `murmur_translate(text, mode="speech")`. The host invokes the tool explicitly; the server does not dispatch agents, listen to the microphone or intercept prompts. The actual MCP SDK is absent in the build environment; protocol round trip is not verified there. A conditional functional test runs when the SDK is available. Actual host configuration remains manual and host-specific.

## Operational and performance evaluation

1. With Handy's current model, dictate a 10–20 second task with a correction and praise/failure. Compare raw and post-processed results. Verify scope, identifiers and corrections; paste into a draft rather than submitting automatically.
2. Compare release-to-text and release-to-translated-prompt timing using comparable takes. Evaluate existing Handy model before changing it; optional Parakeet versus Whisper benchmark on the owner's hardware. No claim about the fastest model without local measurement. A separate ASR engine is not needed for this path.
3. After confirmation, implement small portable skills for Swarm, Cook, Narrate and Verdict, drawing on the approved references. Add retrieval/activation through MCP rather than duplicating language rules. Then adapt the independent Murmur overlay's small-window UX and IPC boundary, preferably retaining existing frontend technology where useful. Evaluate actual source dependencies and MIT attribution before incorporating source. No Prompt-Rig dependency.

## Baseline and results

GitHub metadata labels the December 16 commit c4b1c9d as 0.8, but the retrieved `runtime/xqc.py` and supplied `Murmur-main(1).zip` expose the v0.7 text CLI, not the separately delivered v0.8 audio CLI. This slice is additive and works against that supplied v0.7 baseline; it does not replace the separately delivered v0.8 files. The actual local workspace may differ. Workspace policy files referenced by `REPO_POLICY_POINTER.md` could not be accessed; no remote repository changes made. Build tests: six bridge/tool-function tests passed (real local HTTP); four relevant existing translator regression tests passed. MCP stdio test skipped because the SDK is not installed here. Actual Handy integration, live MCP host integration, audio model performance and overlay are pending. No claims of completion for these items.
