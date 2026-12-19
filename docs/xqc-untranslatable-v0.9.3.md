# Murmur XQC v0.9.3 — Untranslatable Expression Fallback

## Overview
Adds deterministic detection and structured AI prompt fallback when Murmur encounters transcriptions or expressions that cannot be fully resolved by static local lookup rules (such as evolving slang, out-of-context idioms, phonetic STT collisions, or mixed partially resolved commands).

## Files Added
* `docs/murmur-intent-reference.md` — Interpretive reference guide consulted by downstream AI agents (Codex CLI, MCP clients, OpenClaw/Hermes).
* `runtime/untranslatable.py` — Translatability assessor (`assess_translatability`), prompt formatter (`format_untranslatable_prompt`), and CLI (`python runtime/untranslatable.py`).
* `runtime/apply_untranslatable_hook.py` — Non-destructive hook installer for `runtime/xqc.py` and `runtime/handy_bridge.py`.
* `tests/test_untranslatable.py` — Unit and CLI verification tests.

## CLI Examples
```powershell
# Fully resolved expression passes through cleanly
python runtime/untranslatable.py --text "Swarm it on the city map" --resolved "Parallelize independent work on the city map where useful; coordinate results."

# Unmapped / evolving slang wraps with `# Murmur — Untranslatable Expression`
python runtime/untranslatable.py --text "Lock in on login, then turbo-yeet the leftover gremlins" --resolved "Focus on login."
```
