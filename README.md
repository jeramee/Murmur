# Murmur

**A language disguised as procedure, a procedure disguised as notes, and now a way to make your computer listen to the nonsense coming out of your mouth.**

Murmur is a language disguised as procedure, and a procedure disguised as notes. (Technically, it's a DSL.)

Murmur is the mumble rap of programming: a deliberately blurred medium where code, intent, automation, and half-finished thought slur together into something strangely executable. It lives in the space between language, workflow, and invocation, where planning, prompting, scripting, and execution start to sound like the same song.

It is a Markdown-and-YAML-based programming system where executable intent lives in human-readable documents instead of being buried inside a large opaque runtime.

Murmur should feel unclear in the best possible way at first glance: half to-do list, half ritual, half program. The runtime stays small. The documents carry the meaning.

Murmur is built on a dangerous idea: you do not need polished syntax, elite credentials, or priest-level computer science rituals to make software move. You just need to produce actionable intent with a low enough nonsense-to-signal ratio that reality starts to obey. You road the short bus to school; well my friend, you are in luck because you can still become a millionaire and maybe even a billionaire just by Murmuring non-nonsensical BS!

Start crushing it today, take your vibe coding to the next level, and leave your OPS in the dust with Murmur!

---

## Quick Start

1. **Open Murmur** (the local bridge and modified Handy app) and click into the intended input field.
2. **Press `Ctrl+Shift+Space`** to invoke the configured voice-to-prompt workflow (`transcribe_with_post_process`, routed to the local `murmur-direct` bridge).
   - **Hold or toggle:** Configured as `hold_or_toggle` (`300 ms` threshold). A quick tap starts recording and a second tap stops it; holding for `300 ms` or longer records while held and stops on release. Press `Esc` to cancel an active recording.
   - **Ordinary dictation:** `Ctrl+Space` records and inserts speech without XQC post-processing.
3. **Speak naturally**, including informal language, gaming slang, or spoken corrections (for example, *"Swarm it on the map. Mega cook the cars. Scratch that. Lock in on gameplay."*).
4. **Use the resulting translated text:** Murmur automatically pastes the structured prompt into your focused input field via `Ctrl+V` (without auto-submitting `Enter`).

See the full **[Murmur User Guide](docs/user-guide.md)** for setup, translation modes, floating indicator states, troubleshooting, and limitations.

---

## Murmur has found its voice

Apparently, typing nonsense wasn't enough. Now you can say it out loud.

Murmur has evolved beyond its original Markdown-and-YAML programming language into an experimental voice-driven interface for programming, prompting, and automation.

Using a modified version of [Handy by cjpais](https://github.com/cjpais/Handy), Murmur can capture speech and insert transcribed text into desktop applications. Its XQC processing layer can translate supported slang, spoken corrections, and rough instructions into more actionable prompts. The development also draws on [xqcstack by lucifertrj](https://github.com/lucifertrj/xqcstack) and [murmur by mouadja02](https://github.com/mouadja02/murmur). These are independent projects worth visiting in their own right.

You don't have to speak Python, memorize terminal commands, or explain yourself like you're defending a doctoral dissertation.

Just Murmur.

### Three parts of the same idea

**1. Murmur DSL**

The original Markdown-and-YAML workflow language. Human-readable documents describe what should happen, while the runtime provides the execution primitives.

**2. XQC Patch**

A conversational intent translator. It interprets supported slang, gaming terminology, informal instructions, corrections, and transcribed speech while preserving the original meaning and context. See [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack), an upstream reference and influence on Murmur’s XQC-related development.

**3. Murmur Voice**

A desktop dictation interface built around a modified version of [cjpais/Handy](https://github.com/cjpais/Handy), combined with Murmur’s processing and local bridge. It allows spoken instructions to enter the same workflow as typed instructions. There is also a separate project called [murmur by mouadja02](https://github.com/mouadja02/murmur)—an amusing coincidence of names and another upstream reference worth acknowledging.

The objective isn't to replace programming languages or coding agents. It's to make communicating with them less ridiculous.

**Speak it. Type it. Script it. Murmur it.**

Murmur is currently focused on **meta-harness workflows** and voice-to-intent translation. Direct discovery and control of basic coding harnesses is a separate future project; any experimental hooks or handles should not be mistaken for tested, supported integrations.

## What Murmur is

- a human-readable workflow language
- a Markdown-first executable spec format
- a tiny runtime with stable primitives
- a place where notes, procedures, and programs start to blur
- a good substrate for AI-assisted authoring without making AI the sole source of truth
- an evolving voice-driven interface for coding, prompting, and automation

## What Murmur is not

- a replacement for low-level or performance-critical languages
- a pure natural-language execution engine
- a promise that ambiguity is always good
- a type-theory research project
- a guarantee that every spoken instruction will be interpreted correctly
- a fully integrated interface for every coding harness

## Core idea

In Murmur, the runtime knows how to execute.

The documents say what should happen.

That means a Murmur program can look like documentation, planning, operations, or a checklist while still being executable.

Voice and XQC processing provide additional ways to prepare instructions. They do not replace the original DSL.

## Example

A Murmur workflow can be written as a `.murmur.md` document:

````md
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
````

## Repository map

The original language components include:

- `docs/manifesto.md` — language concept and homepage-style copy
- `docs/command-dictionary-v0.md` — Murmur command dictionary v0
- `docs/syntax-spec-v0.md` — formal syntax and semantic design for Murmur v0
- `examples/` — example `.murmur.md` programs
- `runtime/` — Python parser, runtime, and additional processing components

The expanded application also includes deployment tooling, tests, and release documentation.

See the repository's current file tree for the available packaging and launcher components.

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

The original Python DSL remains intentionally small and incomplete. It exists to prove the shape of the language, not to declare the design finished.

The Windows voice application is a related, more recent development. Its packaging, dictation, and local bridge are separate from the original DSL runtime.

## Running the prototype

```bash
python3 runtime/murmur.py examples/greet_visitor.murmur.md --input visitor=Milord --input formal=true --input mood=awake
```

The Python prototype covers a compact v0.1-ish slice of the language:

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

See [the XQC Patch documentation](https://github.com/jeramee/Murmur/blob/main/docs/xqc-patch.md) for the vocabulary, examples, transcript sources, and limitations.

No affiliation with or endorsement by xQc is implied.

### XQC Pack development history

**v0.2 — Expanded vocabulary**

Expanded the original vocabulary to 97 contextual concepts and 320 phrase aliases, drawing on Urban Dictionary, gaming slang, Twitch culture, internet memes, and conversational expressions.

It recognizes everything from full send and speedrun to mid, janky, copium, and we're so back, while keeping praise, criticism, and actual instructions distinct in context.

**v0.3 — Windows text input/output**

Repaired redirected text input/output on Windows and improved recognition of spoken corrections and repeated instructions.

At this stage, voice capture remained planned; transcribed text was supported.

**v0.4 — Cooking terminology**

Refined cooking terminology:

- "you cooked" normally expresses approval
- "we're cooked" and "I'm cooked" indicate failure
- "overcooked" indicates failure or excessive effort
- bare "cooked" is not classified automatically

The converter supports 99 concepts and 396 phrase aliases.

**v0.5 — Local contextual intent distillation**

Added optional local contextual intent distillation.

```bash
python runtime/xqc.py --mode distill --text "Swarm it. Mega cook the cars. Scratch that. Lock in on gameplay."
```

This mode resolves supported conversational instructions and straightforward corrections, collapses adjacent repeated requests, and distinguishes praise from failure.

Ambiguous or complex instructions retain their wording for the receiving agent.

The original translator and Murmur DSL remain unchanged; no AI service or voice integration is required.

**v0.6 — Long-form speech preparation**

Added optional long-form speech preparation.

```bash
python runtime/xqc.py --mode speech dictation.txt
```

This mode distills already-transcribed dictation, removes narrowly recognized hesitation fillers, consolidates repeated swarm requests, and handles supported spoken corrections.

Recognizable recorded dialogue retains its speaker markers and original wording for contextual interpretation.

Existing modes and the Murmur DSL remain unchanged.

At this stage, microphone capture and speech recognition were still planned.

**v0.7 — Optional AI-assisted semantic translation**

Added optional AI-assisted semantic translation through `--mode ai`.

An existing Chat Completions-compatible model endpoint and model identifier can be configured to turn complex speech or informal instructions into a resolved technical prompt.

The model receives the original text and relevant vocabulary hints only when AI mode is explicitly selected.

All existing offline modes and the Murmur DSL remain unchanged.

No additional Python dependencies, provider account, or microphone are required for offline use.

See [XQC Patch documentation](https://github.com/jeramee/Murmur/blob/main/docs/xqc-patch.md) for configuration and limitations.

### Later development — Handy-based voice integration

The earlier XQC releases processed typed text or previously transcribed speech.

Subsequent development introduced a modified Handy desktop application, local bridge, XQC processing routes, and optional coding-agent delivery.

This is a separate development stage, not a retroactive claim that microphone capture existed in v0.3 through v0.7.

## Murmur Voice

Murmur Voice combines Handy-based speech transcription with Murmur's existing intent-processing capabilities.

### What it does

The current Windows implementation provides:

- desktop microphone transcription through the modified Handy application
- text insertion into a focused desktop application
- XQC interpretation of supported conversational instructions
- local HTTP bridge endpoints
- a browser-accessible Voice Desk
- optional Codex CLI queue delivery

For example, speaking:

> Swarm the city map.

can produce an actionable instruction such as:

> Parallelize independent work on the city map where useful; coordinate results.

The exact output depends on the selected mode, input, and recognized vocabulary.

### How it works

```text
Speech or typed text
        |
        v
Handy transcription / text input
        |
        v
Murmur bridge and XQC processing
        |
        +--> Desktop text insertion
        |
        +--> Prepared prompt
        |
        +--> Optional supported coding-agent route
```

Murmur does not need a remote AI service for its basic offline text-processing modes.

Optional external AI endpoints and coding-agent delivery are separate capabilities and may have their own requirements.

### Planned always-on voice mode

A future **Always-on dictation** option is intended for people who want to speak naturally to an AI chat window, including ChatGPT, without holding a push-to-talk key for every utterance. This is a planned feature, **not a currently verified capability**.

The proposed behavior is a simple user-controlled toggle in the desktop application's settings (or Voice Desk if it can control the same runtime setting). When enabled, Murmur would keep the microphone capture session active, transcribe speech in successive utterances, and insert text into the selected or focused input. When disabled, the existing push-to-talk workflow remains available. The interface should clearly indicate when listening is active and offer an immediate stop control.

Always-on dictation is **not** the same as automatic submission to ChatGPT, an always-running coding agent, or an API integration. Submission behavior would need to be separately defined and tested; ordinary focused-field insertion does not guarantee that a website accepts or sends the text.

### Spoken-command presets: Mentat Protocol and Street Protocol

Murmur Voice includes configurable spoken-command presets for **Mentat Protocol** and **Street Protocol**. Users can select a preset in Voice Desk, edit individual phrases, and persist overrides. On Handy's `/v1/chat/completions` post-processing path, the local bridge recognizes exact configured `paragraph_break` (`\n\n`) and `new_prompt_section` (`\n\n---\n\n`) phrases before XQC processing and returns plain-text boundaries in place of the spoken command.

This text-boundary handling is verified by bridge HTTP fixture tests; live desktop acceptance (microphone capture, Handy paste, and focused-app rendering) remains unverified. All other actions (start, pause, resume, stop, correction, and submit), always-on dictation, and a plain-English preset remain **planned and inactive**.

**Mentat Protocol** is a playful *Dune*-inspired vocabulary for communicating with an AI. These are original Murmur command mappings inspired by the fictional Mentats, **not verbatim commands from the books or films**.

| Action | Spoken command |
| --- | --- |
| Start listening | **Initiate computation** |
| Pause listening | **Suspend computation** |
| Resume listening | **Resume computation** |
| Paragraph break | **New quadrant** |
| New prompt section | **New sector** |
| Submit to AI | **Copy transmission** |
| Stop session | **End transmission** |
| Correction mode | **Revise projection** |

**Street Protocol** is Murmur's original, tongue-in-cheek gangster-lingo alternative.

| Action | Spoken command |
| --- | --- |
| Start listening | **Open the block** |
| Pause listening | **Lay low** |
| Resume listening | **Back in business** |
| Paragraph break | **Cut a new verse** |
| New prompt section | **Next hustle** |
| Submit to AI | **Send the package** |
| Stop session | **Close up shop** |
| Correction mode | **Run that back** |

A plain-English preset and fully custom phrases are also envisioned. No preset is affiliated with a film franchise or an upstream speech-recognition project.

The intended implementation would distinguish recognized commands from ordinary dictated text, avoid inserting command phrases into the message, and **submit only on an explicit submission command** when the destination supports that action. Pausing and stopping must remain distinct: a paused session may listen only for a resume phrase, whereas a fully stopped session would require the existing control or hotkey to restart. These behaviors require implementation and real desktop/browser testing; no automatic ChatGPT submission or harness support is promised today.

### Harness integration and testing status

Murmur's current integration work primarily targets **meta-harnesses** and their workflows. Experimental hooks, handles, or delivery routes for individual coding harnesses have **not been comprehensively end-to-end tested**. A queue acknowledgement or bridge response is not proof that a coding agent received, interpreted, or executed a request.

Future work may test the existing integration points against real running sessions, improve delivery feedback, and explore automatic detection of **basic coding harnesses**.

For now, Murmur is primarily focused on **meta-harnesses** and the people already comfortable working with them.

Basic harnesses? Those are for the NOOBS. But don't worry, I'll eventually get around to making Murmur work for everyone else, too.

Basic-harness discovery and automatic selection remain future projects, not existing functionality or a public-release guarantee.

### Handy compatibility

The bundled or staged Handy component is a modified build based on a particular upstream release.

It is not an official Handy distribution.

It is not guaranteed to work with newer Handy releases.

Murmur does not promise continuous compatibility with upstream Handy, and users should not assume that replacing its modified executable with the newest upstream download will preserve the integration.

The owner may provide rebuild tooling or update the dependency in a future release, but automatic recompilation and ongoing upstream parity are not current requirements.

## Windows installation and portable distribution

> **Source repository vs. compiled release:** This GitHub source repository contains the Python DSL, XQC translator, local bridge source, tests, and PowerShell build/install scripts—it does **not** include prebuilt `MurmurBridge.exe` or `handy.exe` binaries. Building a Windows portable package requires Python 3.13, PyInstaller, and a staged Handy binary (see [CONTRIBUTING.md](CONTRIBUTING.md)).

Murmur is being prepared in two distribution forms:

**Windows installer**

Installs the packaged application and its included runtime components.

**Portable distribution**

Provides an application folder that can be extracted and run without a conventional installation procedure.

The December 18, 2026 release candidate has been built and subjected to packaging smoke tests. It remains an internal review candidate until the remaining desktop acceptance and redistribution questions are resolved.

Do not treat the candidate as a fully qualified public release.

### Current release limitations

- The modified Handy build is tied to a particular upstream version.
- The transcription model may need to be downloaded on first use.
- Application settings and personal vocabulary may remain in the user's AppData profile.
- Some desktop acceptance checks remain outstanding.
- Additional coding-harness integrations are planned rather than completed.
- Existing experimental hooks and handles have not undergone comprehensive live end-to-end testing.
- Always-on dictation and basic-harness detection are planned, not verified features.
- Public redistribution of Handy's restricted branding assets has not been cleared.

See the release documentation in `docs/` and the third-party notices before distributing packaged binaries.

## Coding-agent integrations

Murmur is intended to become a practical voice and text interface for coding agents. Current development focuses on meta-harness workflows; direct basic-harness detection and selection remain future work.

The idea is simple: describe the work in ordinary language, let Murmur prepare the instruction, and deliver it to a supported coding environment.

### OpenAI Codex CLI

**Status: Initial optional queue integration implemented; further integration planned.**

Murmur has an optional route for delivering prepared instructions to an existing Codex CLI session.

The bridge can report a queue request as accepted without claiming that the receiving agent executed the instruction.

Planned enhancements include improved session selection, delivery feedback, and integration with additional workflows.

Source: [OpenAI Codex](https://github.com/openai/codex)

### Claude Code

**Status: Planned integration.**

Potential capabilities include direct prompt delivery, session-aware interaction, and hooks for exchanging instructions and workflow status.

The integration should reuse Claude Code's supported interfaces rather than requiring a separate orchestration framework.

Source: [Claude Code](https://code.claude.com/docs/en/overview)

Hooks reference: [Claude Code Hooks](https://code.claude.com/docs/en/hooks)

### Google Antigravity

**Status: Planned integration.**

Murmur may provide voice-driven instruction delivery to Google Antigravity's coding environment, with appropriate handling of sessions, workspaces, and execution status.

The specific integration method has not been finalized.

Source: [Google Antigravity](https://antigravity.google/)

### Future integrations

The broader goal is to support additional coding tools without tying Murmur's DSL or XQC translator to a single provider.

New adapters will be added when there is a useful supported interface and a concrete implementation requirement.

Murmur is not intended to become another giant orchestration framework.

## Origins, influences, and acknowledgments

Murmur began as a domain-specific language built around structured instructions and executable documents.

It evolved through several related ideas:

1. Human-readable programming through Markdown and YAML.
2. Conversational instruction translation through the XQC Patch.
3. Voice-driven input through a modified Handy application.
4. Optional direct communication with coding agents.

The result combines original Murmur development with ideas, code, and capabilities originating in other projects.

### Murmur

Created and developed by [jeramee](https://github.com/jeramee).

Repository: [jeramee/Murmur](https://github.com/jeramee/Murmur)

The project includes the original DSL, subsequent XQC adaptations, voice integration work, packaging, and additional application code.

### Handy

Handy provides the underlying speech-to-text desktop application used in the voice implementation.

Original project: [cjpais/Handy](https://github.com/cjpais/Handy)

Website: [handy.computer](https://handy.computer)

Murmur uses a modified build of Handy. The original Handy project and its contributors deserve credit for the speech-transcription foundation.

Handy is licensed under MIT for its open-source code, but its name, logo, icon, and brand assets have separate restrictions. Consult the upstream repository and third-party notices before redistribution.

### XQC Patch and conversational coding influences

The XQC Patch was influenced by xQc's public vibe-coding experiments and the practical challenge of translating informal, spoken instructions into actionable programming tasks.

Murmur's implementation provides its own operational interpretations of supported expressions.

The project does not claim affiliation with or endorsement by xQc.

The development notes include research links, transcripts, and sources used when constructing the vocabulary.

See [XQC Patch documentation](https://github.com/jeramee/Murmur/blob/main/docs/xqc-patch.md).

### Additional upstream projects and acknowledgments

**xqcstack — lucifertrj**

Repository: [lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack)

Acknowledgment of the xqcstack project as a reference and influence in Murmur's XQC-related development.

**murmur — mouadja02**

Repository: [mouadja02/murmur](https://github.com/mouadja02/murmur)

Acknowledgment of this separate Murmur project as an upstream reference in Murmur's development history.

These projects are credited independently. Specific code reuse and licensing obligations should be documented against the actual incorporated source files in `THIRD_PARTY_NOTICES.md`.

### The general principle

Credit the people who built the foundations. Credit the people who wrote the code. Credit the people who supplied the ideas.

And credit the person who decided all this stuff should work together when somebody starts talking nonsense into a microphone.

## License

See the repository's [LICENSE](https://github.com/jeramee/Murmur/blob/main/LICENSE) for the currently published project license.

Murmur's license does not replace the licenses or other rights associated with third-party components.

See `THIRD_PARTY_NOTICES.md` for bundled dependencies, upstream attribution, and redistribution considerations.

A possible future license change is not adopted by this README.

## Project status and roadmap

### Existing development

- Original Murmur DSL and Python prototype
- XQC Patch and vocabulary expansion
- Local contextual distillation
- Optional AI-assisted prompt translation
- Handy-based desktop voice integration
- Local bridge and Voice Desk
- Initial Codex CLI queue delivery
- Windows installer and portable release candidate

### Planned development

- Finish public release acceptance and distribution clearance
- Improve installation and portable documentation
- Add a user-controlled always-on dictation mode for conversational AI input
- Expand spoken-command support beyond the implemented Mentat/Street preset configuration and bridge text-boundary handling to include live-verified desktop insertion, lifecycle controls, explicit submit phrases, and a plain-English preset
- Test existing experimental hooks and handles against real harness sessions
- Explore basic-harness detection and selection as a separate future project
- Add additional Codex CLI session controls
- Add Claude Code hooks and integration
- Add Google Antigravity integration
- Consider additional coding harness adapters
- Consider optional Handy rebuild tooling if future maintenance justifies it

These roadmap items are intentions, not delivery commitments.

### Voice command development roadmap

Murmur includes configurable Mentat Protocol and Street Protocol presets and bridge-level text-boundary handling (`paragraph_break` and `new_prompt_section`), with lifecycle, correction, and submission actions planned.

See the [Voice Command Roadmap — Mentat and Street Protocols](docs/voice-command-roadmap.md)
for the approved commands, planned behavior, and implementation status.

## Documentation

- [User guide](docs/user-guide.md)
- [XQC Patch](docs/xqc-patch.md)
- [Language manifesto](docs/manifesto.md)
- [Command dictionary](docs/command-dictionary-v0.md)
- [Syntax specification](docs/syntax-spec-v0.md)
- [Quick start](docs/quick-start.md)
- [Architecture](docs/architecture.md)
- [Configuration](docs/configuration.md)
- [Troubleshooting](docs/troubleshooting.md)
- [Release notes](docs/release-notes.md)
- [Third-party notices](THIRD_PARTY_NOTICES.md)
- [Contributing](CONTRIBUTING.md)

Some of the newer documents are currently present in the local release-candidate worktree and may not yet be published on GitHub.

---

## Final word

Murmur began with a simple idea: executable intent shouldn't require an elaborate programming ritual.

Now it can begin with a document, a typed instruction, or a spoken thought.

The language still looks like planning, reads like documentation, and executes like software.

The difference is that now you can mumble your way into the process.

**Start crushing it today, take your vibe coding to the next level, and leave your OPS in the dust with Murmur!**
