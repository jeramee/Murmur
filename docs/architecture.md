# Architecture and integration boundaries

```text
Microphone -> Handy capture/transcription -> local OpenAI-compatible HTTP request
                                       -> Murmur bridge route -> response -> Handy insertion
                                                        -> optional Voice Desk review
                                                        -> optional Codex CLI queue (explicit route/configuration)
```

- **Handy** owns capture, transcription model configuration, shortcut/overlay behavior, and focused-app text insertion.
- **MurmurBridge** (`runtime/handy_bridge.py`, packaged as `MurmurBridge.exe`) binds to loopback and advertises route IDs at `/v1/models`. Its completion endpoint processes the selected route and returns the result.
- **XQC** (`runtime/xqc.py` and imported runtime modules) performs existing deterministic/local transformations and optional AI endpoint processing only when explicitly selected. Personal vocabulary is managed by existing bridge/control behavior and persisted separately.
- **Voice Desk** is a local review interface served by the bridge. Review/copy behavior is distinct from Handy's focused-app insertion.
- **Codex CLI** delivery is optional. When configured with a thread, `murmur-codex` uses the existing `codex queue` integration. Acceptance by CLI is not execution evidence.
- **MCP** is optional and requires host and SDK setup. It is not required for dictation.
- **Murmur DSL runtime** (`runtime/murmur.py`) is an independent Markdown/YAML workflow interpreter.

The integration boundary is the current local bridge, optional MCP adapter, and existing optional Codex CLI route. No additional harness adapters or provider authentication are included in this release candidate.
