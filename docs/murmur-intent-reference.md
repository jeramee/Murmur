# Murmur Intent & Untranslatable Expression Reference

This file is the authoritative local interpretive reference for **Murmur** (`C:\000_OpenClawOwnedWorkspace\repos\Murmur`). When Murmur's deterministic lookup tables or local translation rules cannot fully resolve a voice transcription or written expression, downstream AI agents (Codex CLI, MCP clients, OpenClaw/Hermes agents) must consult this reference alongside existing vocabulary, procedural skills, and active conversational context.

---

## 1. Core Interpretive Rules

1. **Preserve Original & Resolved Text:** Never discard the user's raw transcription or any portions that Murmur's deterministic rules already resolved cleanly.
2. **Guidance, Not Exhaustive Grammar:** Definitions in this document and in `docs/xqc-patch.md` / `docs/command-dictionary-v0.md` are **interpretive guidance**, not rigid syntax laws. Slang shifts rapidly, speakers combine idioms figuratively, and STT engines (such as Handy / Whisper) introduce phonetic drift.
3. **Chronological Override Resolution:** Spoken and quick-typed prompts frequently self-correct mid-stream (`"scratch that"`, `"wait no"`, `"actually"`, `"never mind that"`). Apply later explicit corrections to the targeted clause while preserving unrelated earlier instructions.
4. **No Invented Instructions:** If conversational context, file context, and reference patterns make the intent clear, execute it directly. If **material ambiguity** remains (e.g., an unintelligible vocalization like `"BLEH"` or an unresolvable target), surface the ambiguity clearly and ask rather than guessing destructive or unrelated actions.

---

## 2. Murmur Core Command & Expression Primitives

Murmur blends Markdown intent with YAML declarations using expressive verbs:

| Primitive | Operational Meaning | Interpretive Cue |
| :--- | :--- | :--- |
| `declare` / `name` | Define workflow, inputs, or target entity | Sets scope and named artifacts |
| `weave` | Compose/interpolate strings, prompts, or templates | Combine variables and context |
| `distill` | Strip fillers, resolve corrections, extract actionable intent | Core speech-to-intent normalization |
| `utter` / `write` / `store` | Emit visible output or persist files/state | Side effects must remain explicit |
| `heed` / `choose` | Read explicit input or branch on condition | Honor user constraints and mode flags |
| `repeat` / `swerve` | Iterate over targets or pivot execution path | Bounded iteration / conditional redirect |
| `refrain` / `witness` | Deliberate pause/no-op gate or audit trace log | Verification receipts and checkpoints |
| `invoke` | Call external adapter/harness (Codex CLI, MCP, Loop, Calendar) | Bridge intent into execution surface |
| `babble` / `mumble` / `slur` / `garble` | Unstructured, noisy, or partially formed dictation | Requires contextual distillation before action |

---

## 3. XQC / Streamer / Vibe-Coding Slang & Contextual Polarity

When interpreting streamer, gaming, or rapid vibe-coding dictation, resolve tone, polarity, and scope using these patterns:

### Delegation & Parallelism
* **`swarm` / `swarm it` / `deploy more agents` / `swarm until there's no more water in the pond`**:
  * **Meaning:** Parallelize independent subtasks across available sub-agents or workers, coordinate overlapping edits, and integrate results.
  * **Boundary:** A request to swarm authorizes parallel execution of the *stated objective*; it does **not** authorize expanding scope, budget, or token limits unless explicitly stated.

### Effort, Quality & Polarity (Crucial Disambiguation)
* **`cook` / `let him cook` / `you cooked` / `AI cooked`**:
  * **Polarity:** **Positive / Approval.** Indicates strong execution, good output, or permission to continue uninterrupted.
* **`mega cook`**:
  * **Polarity:** **High-Effort Execution.** Make a substantial, thorough, high-effort engineering pass on the named target.
* **`we're cooked` / `I'm cooked` / `it's cooked` / `overcooked`**:
  * **Polarity:** **Failure / Regression / Over-engineered.** Indicates something is broken, failing, stalling, or overcomplicated (`"we're cooked on frame drops"` = diagnose and fix frame-rate drops; `"I overcooked"` = simplify/retract the excessive part).
  * *Note:* Bare `"cooked"` without subject/failure framing (or literal culinary context like `"until the pasta is cooked"`) must **not** be treated as failure.

### Execution, Focus & Diagnostics
* **`full send`**: Proceed decisively end-to-end within the requested scope.
* **`lock in` (on X)**: Focus strictly on target `X` and avoid unrelated tangents or scope creep.
* **`scuffed` / `janky` / `mid`**: Defective, rough, buggy, or mediocre quality; identify the root cause and repair it cleanly.
* **`glow up`**: Improve visual polish, UI/UX presentation, or ergonomics without breaking core behavior.
* **`min-max`**: Optimize performance, latency, load times, or resource usage against real bottlenecks.
* **`stop glazing`**: Drop flattery and filler praise; give candid, direct technical assessment.
* **`show receipts` / `no cap`**: Provide concrete verification (test results, exit codes, diffs, logs) without exaggeration.

---

## 4. Phonetic STT & Dictation Drift Patterns

Voice-to-text pipelines (Handy, Whisper, local STT) frequently produce phonetic near-misses when dictating technical or slang terms:

* `"sworn it"` / `"swarming"` / `"swam it"` -> **`swarm it`** (parallelize task)
* `"Tybo"` -> **`Teebo`** (context-dependent proper noun)
* `"cloud code"` / `"clod code"` -> **`Claude Code`** (coding harness)
* `"codex cue"` / `"codex Q"` -> **`codex queue`** (Codex CLI session queue)
* `"mini max"` -> **`min-max`** (optimize performance)
* `"no cab"` -> **`no cap`** (verify / literal truth)
* `"de-scuff"` / `"unscuff"` -> **`fix anything scuffed`** (repair rough implementation)
* `"BLEH"` / garbled syllables / `[unintelligible]` -> **Unresolved vocalization**; flag as untranslatable and do not fabricate instructions.

---

## 5. Related Repository Files to Consult

When resolving untranslatable or partially resolved expressions, check these local files in `C:\000_OpenClawOwnedWorkspace\repos\Murmur`:
* `docs/xqc-patch.md` — XQC vocabulary rules and translation behavior
* `docs/command-dictionary-v0.md` — Core Murmur command definitions
* `docs/syntax-spec-v0.md` — Markdown + YAML workflow syntax
* `runtime/xqc.py` — Deterministic XQC translator and distillation pipeline
* `runtime/handy_bridge.py` — Local Handy HTTP/MCP bridge (`http://127.0.0.1:7335/v1`)
* `runtime/untranslatable.py` — Untranslatable expression detector and prompt wrapper
