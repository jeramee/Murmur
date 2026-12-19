# Runtime components

This directory contains two related but independent parts of Murmur:

- `handy_bridge.py` is the local OpenAI-compatible HTTP bridge used by the Windows Handy integration. It serves the existing dictation/XQC routes, Voice Desk assets, and an optional Codex CLI queue route.
- `xqc.py` provides the standalone XQC text-processing CLI.
- `murmur.py` executes the separate Markdown/YAML Murmur workflow DSL. It is not needed for Handy dictation.

Handy owns microphone capture and insertion into the focused application. The bridge does not emulate desktop typing. Run `python handy_bridge.py --help` and `python xqc.py --help` for the current CLI options. Product setup, route behavior, configuration, and limitations are documented in the repository [README](../README.md), [user guide](../docs/user-guide.md), and [quick start](../docs/quick-start.md).

The DSL runtime executes `.murmur.md` files and supports primitives including `weave`, `distill`, `utter`, `write`, `heed`, `choose`, `repeat`, `witness`, `store`, `refrain`, and explicit `invoke` adapters. Example:

```powershell
python runtime/murmur.py examples/greet_visitor.murmur.md --input visitor=Milord --input mood=awake
```

The local bridge binds to loopback by default. Optional MCP support requires its separately declared SDK and compatible host setup. It is not required for ordinary dictation.
