# Murmur

Murmur is a language disguised as procedure, and a procedure disguised as notes. (Technically, it's a DSL.)

Murmur is the mumble rap of programming: a deliberately blurred medium where code, intent, automation, and half-finished thought slur together into something strangely executable. It lives in the space between language, workflow, and invocation, where planning, prompting, scripting, and execution start to sound like the same song. 

It is a Markdown-and-YAML-based programming system where executable intent lives in human-readable documents instead of being buried inside a large opaque runtime.


Murmur should feel unclear in the best possible way at first glance: half to-do list, half ritual, half program. The runtime stays small. The documents carry the meaning.

Murmur is built on a dangerous idea: you do not need polished syntax, elite credentials, or priest-level computer science rituals to make software move. You just need to produce actionable intent with a low enough nonsense-to-signal ratio that reality starts to obey. You road the short bus to school; well my friend, you are in luck because you can still become a millionaire and maybe even a billionaire just by Murmuring non-nonsensical BS!

Start crushing it today, take your vibe coding to the next level, and leave your OPS in the dust with Murmur!

## What Murmur is

- a human-readable workflow language
- a Markdown-first executable spec format
- a tiny runtime with stable primitives
- a place where notes, procedures, and programs start to blur
- a good substrate for AI-assisted authoring without making AI the sole source of truth

## What Murmur is not

- a replacement for low-level or performance-critical languages
- a pure natural-language execution engine
- a promise that ambiguity is always good
- a type-theory research project

## Core idea

In Murmur, the runtime knows how to execute.
The documents say what should happen.

That means a Murmur program can look like documentation, planning, operations, or a checklist while still being executable.

## Example

```md
---
declare: workflow
name: greet_visitor
inputs:
  visitor: text
  mood: text
---

# Greet visitor

Purpose: prepare a greeting and speak it.

```yaml
steps:
  - name: weave greeting
    weave:
      pattern: "Good evening, {visitor}. The house is {mood}."
      with:
        visitor: ${inputs.visitor}
        mood: ${inputs.mood}
      into: greeting

  - name: utter greeting
    utter:
      value: ${greeting}
```
```

## Repository map

- `docs/manifesto.md` - language concept and homepage-style copy
- `docs/command-dictionary-v0.md` - full Murmur command dictionary v0
- `docs/syntax-spec-v0.md` - formal syntax and semantic design for Murmur v0
- `examples/` - example `.murmur.md` programs
- `runtime/` - starter Python parser/runtime

## Design principles

1. Markdown carries intent, explanation, and examples.
2. YAML carries executable declarations.
3. The runtime is generic and mostly ignorant.
4. Side effects must be visible.
5. AI may assist, but specs stay authoritative.
6. Words should sound descriptive, expressive, and a little haunted.

## Command vocabulary

Murmur prefers words shaped like acts of expression, interpretation, and response.

Examples:

- `declare`
- `name`
- `weave`
- `turn`
- `distill`
- `utter`
- `heed`
- `swerve`
- `refrain`
- `witness`
- `bless`
- `babble`
- `mumble`
- `slur`
- `garble`

## Prototype status

This repository contains a starter implementation in Python. It is intentionally small and incomplete. It exists to prove the shape of the language, not to declare the design finished.

## Running the prototype

```bash
python3 runtime/murmur.py examples/greet_visitor.murmur.md --input visitor=Milord --input formal=true --input mood=awake
```

The Python prototype now covers a compact v0.1-ish slice of the language:

- value work: `weave`, `distill`
- visible output and persistence: `utter`, `write`, `store`, `witness`
- explicit intake and control flow: `heed`, `choose`, `repeat`, `refrain`
- integration boundary: `invoke` for explicit surface adapters such as loop, settings, and calendar

Examples that exercise those commands live in `examples/`, including `repeat_chorus.murmur.md`, `refrain_guard.murmur.md`, and `integration_status.murmur.md`.

## Murmur in one line

**Murmur is a language that looks like planning, reads like documentation, and executes like software.**

## The XQC Patch (XQC Pack)

Murmur has now been improved with the XQC Pack. Inspired by xQc's adventures in vibe coding, the XQC Patch translates the language of the terminally online into actionable AI prompts. You can now swarm it, mega cook it, zerg it, lock in, tell the agents they've overcooked, or ask them to fix something scuffed. Murmur takes the mumbo jumbo, supplies the operational meaning, and keeps the original intent intact.

The optional converter supports informal text, transcribed speech, and existing `.murmur.md` documents. It produces a prompt for an AI assistant or coding harness; the original Markdown/YAML runtime remains unchanged.

```bash
python3 runtime/xqc.py --text "Swarm it on the map. Mega cook the cars. Scratch that. Lock in on gameplay."
python3 runtime/xqc.py examples/greet_visitor.murmur.md
```

See [the XQC Patch documentation](docs/xqc-patch.md) for the vocabulary, examples, transcript sources, and limitations. No affiliation with or endorsement by xQc is implied.

The XQC Pack v0.2 expands the original vocabulary to 97 contextual concepts and 320 phrase aliases, drawing on Urban Dictionary, gaming slang, Twitch culture, internet memes, and conversational expressions. It recognizes everything from full send and speedrun to mid, janky, copium, and we’re so back, while keeping praise, criticism, and actual instructions distinct in context. See the grouped vocabulary in [the XQC Patch documentation](docs/xqc-patch.md).

The XQC Pack v0.3 repairs redirected text input/output on Windows and improves recognition of spoken corrections and repeated instructions. Voice capture is a proposed future addition; transcribed text is supported now.

The XQC Pack v0.4 refines cooking terminology: "you cooked" normally expresses approval, "we’re cooked" and "I’m cooked" indicate failure, and "overcooked" indicates failure or excessive effort. Bare "cooked" is not classified automatically. The converter supports 99 concepts and 396 phrase aliases.

The XQC Pack v0.5 adds optional local contextual intent distillation. Use `python runtime/xqc.py --mode distill --text "Swarm it. Mega cook the cars. Scratch that. Lock in on gameplay."` to resolve supported conversational instructions and straightforward corrections, collapse adjacent repeated requests, and distinguish praise from failure. Ambiguous or complex instructions retain their wording for the receiving agent. The original translator and Murmur DSL remain unchanged; no AI service or voice integration is required.

The XQC Pack v0.6 adds optional long-form speech preparation. Use `python runtime/xqc.py --mode speech dictation.txt` to distill already-transcribed dictation, remove narrowly recognized hesitation fillers, consolidate repeated swarm requests, and handle supported spoken corrections. Recognizable recorded dialogue retains its speaker markers and original wording for contextual interpretation. Existing modes and the Murmur DSL remain unchanged. Microphone capture and speech recognition are still planned, not required.

The XQC Pack v0.7 adds optional AI-assisted semantic translation through `--mode ai`. Configure an existing Chat Completions-compatible model endpoint and model identifier to turn complex speech or informal instructions into a resolved technical prompt. The model receives the original text and relevant vocabulary hints only when AI mode is explicitly selected. All existing offline modes and the Murmur DSL remain unchanged. No additional Python dependencies, provider account, or microphone are required for offline use. See [the XQC Patch documentation](docs/xqc-patch.md) for configuration and limitations.
