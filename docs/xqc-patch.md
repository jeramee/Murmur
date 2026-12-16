# Murmur — XQC Patch (XQC Pack)

First-pass optional prompt converter, 2026-12-16.

## Purpose and boundary

Murmur's original DSL remains unchanged. XQC is an authoring layer that converts rough notes, gaming/streaming slang, or speech transcripts into a self-contained agent prompt containing contextual technical interpretations and the complete original intent. It does not execute a workflow, invoke an AI service, install speech recognition, spawn agents, allocate tokens, or alter settings. The target agent interprets scope, negation, corrections, and references. A dictionary cannot resolve every free-form ambiguity by itself.

## Usage

From the repository root, with Python 3.10 or newer (no additional converter dependencies):

```bash
python3 runtime/xqc.py --text "Swarm it on the map. Mega cook the cars. Scratch that. Lock in on gameplay. No cap."
python3 runtime/xqc.py examples/xqc_game_request.txt
python3 runtime/xqc.py examples/greet_visitor.murmur.md
python3 runtime/xqc.py --mode slang notes.txt > prompt.md
cat notes.txt | python3 runtime/xqc.py > prompt.md
```

The converter auto-detects `.murmur.md` paths and workflow frontmatter. Use `--mode murmur` or `--mode slang` to override. In Murmur mode the source is carried intact, with instructions for respecting declarations, conditions, nested steps, references and the existing runtime. In slang mode the generated prompt contains the matching phrase guide and the original wording in chronological order. Longest phrases take precedence over shorter overlapping matches; repeated concepts are listed once. The source itself is never rewritten. Negated, quoted, literal, or descriptive mentions may appear in the guide but are not themselves directives. The receiver must use context. Audio/video references must be supplied to the receiving agent separately; this converter does not analyze media.

## Vocabulary

The following are **Murmur-specific interpretations**, not claims that these are the universal meanings of slang. Transcript-inspired entries are distinguished from general slang and authored extensions. The actual phrase aliases and operational definitions live in `runtime/xqc.py`.

| Phrase | Intended agent behavior | Basis |
|---|---|---|
| swarm it / mega swarm / zerg it | Parallelize independent work and coordinate outputs | xQc transcripts |
| swarm less / don't cook too hard | Reduce redundant parallel work | xQc follow-up stream |
| end swarm | Stop adding workers and coordinate remaining work | xQc follow-up stream |
| mega cook / cook mode | High-effort work within the requested scope | supplied transcript |
| let him cook | Let current work proceed | transcript and slang references |
| overcooked / we're cooked / scratch that | Failure or excessive complexity; repair or simplify, and retract only as directed | supplied and follow-up transcripts |
| recalibrate / restabilize | Recover the current work state and resume | supplied transcript |
| repopulate the workstations | Allocate available workers to remaining independent tasks | supplied transcript |
| fire yourself / smooth transition | Handoff to the requested recipient | supplied transcript |
| don't speak when I'm speaking | Wait for complete user input when supported | supplied transcript |
| do the Git thing | Determine the intended version-control operation, not assume one | supplied transcript |
| lock in | Focus on the objective | Urban Dictionary |
| scuffed | Diagnose and improve a rough or faulty result | Urban Dictionary |
| no cap | Report candidly, without exaggeration | Cambridge Dictionary / Dictionary.com |
| nerf / buff / too OP | Adjust specified feature strength or balance if requested | gaming slang |
| slop / garbage | Address identifiable quality deficiencies | transcript and general slang |
| ship it / juice it / clutch up | Prepare delivery / increase a specified capability / address a blocker | authored engineering interpretations |
| 10x | Treat a multiplier as a measurable target, not a guarantee | supplied transcript |
| play mode / working prototype | Produce a runnable result for direct feedback | supplied and follow-up transcripts |
| like this / watch this | Interpret an actual supplied demonstration | supplied transcript |

## Transcript research and source register

These references are links and short paraphrases, not copied transcript corpora. Automatic captions may mishear technical terms and speaker names. The fan animation is a dramatization, not evidence that the depicted events occurred.

1. **Matt / Forward Future — Why xQc’s Vibe Coding Obsession Is a Huge Win for AI** (published December 14, 2026): https://www.youtube.com/watch?v=I_DQY3v5Hfo — supplied transcript. 2:11–4:16: swarm, mega cook, self-correction; 5:27–6:51: feedback on audio; 6:52–9:15: agent handoff and custom vocabulary; 12:23–13:29: Git ambiguity; 13:30–15:03: the translator idea; 15:04–17:42: demonstrated movement. The moderator also discusses ambitious performance targets and the costs of excessive parallelism.
2. **xQc Vibe Coded 9 GAMES in Unreal Engine 5... ft. Lauren Tan & Thariq** (transcript indexed December 15): https://aivideotranscript.com/video/xqc-vibe-coded-9-games-in-unreal-engine-5-ft-lauren-tan-9Ua34HrWjXc — long-form caption transcript. Around 3:03:48, the conversation recommends turning free-form speech into technically precise terminology while retaining the idea. It also discusses parallel coordination overhead; later footage includes reduced parallelism after frame drops, explicit revisions to passenger seating, and stopping a swarm. These are stronger examples of the need to preserve corrections than a static slang replacement table.
3. **SWARM IT!!! — xQc Animation** (transcript added December 15): https://aivideotranscript.com/video/swarm-it-xqc-animation-74PNjnzFzGk — fan recreation uses stream voice lines but invents fictional visual events. Useful as a humorous example of unclear work division, not as a factual incident record.
4. **xQc Vibe Coding Highlights: Claude Tries to Escape** (published December 12): https://www.youtube.com/watch?v=nWIKgMSPiBw — chapter descriptions index the December 8–11 streams, early experiments, agent coordination, cost, and provider handoff. Full captions not retrieved.
5. **xQc Tries Vibe Coding a Roblox Game #1**: https://www.youtube.com/watch?v=uaCyO5FRyyo — official channel upload, early source footage. Full captions not retrieved.
6. **TBPN, Astra Games / Skydive / Blackwells in China** (December 14): https://spoken.md/episode/astra-games-skydive-blackwells-in-china-alex-atallah-1000807513280 — discussion transcript about the public response and spoken coding workflow; secondary commentary.
7. **Andrej Karpathy's February 2, 2025 vibe-coding post**, reproduced February 6: https://simonwillison.net/2025/feb/6/andrej-karpathy/ — earlier independent case of voice-directed code authoring and iterative correction. Murmur preserves the specification rather than requiring users to ignore code.

### Slang research

- Urban Dictionary, [locked in](https://www.urbandictionary.com/define.php?term=locked+in) and [scuffed](https://www.urbandictionary.com/define.php?term=Scuffed): focus and rough/undesirable outcomes; community definitions vary.
- Know Your Meme, [Let Him Cook](https://knowyourmeme.com/memes/let-him-cook-let-that-boy-cook): documents the expression's association with Lil B and creative freedom.
- Dictionary.com, [let him cook](https://www.dictionary.com/culture/slang/let-him-cook) and [no cap](https://www.dictionary.com/culture/slang/no-cap): contextual expressions, including ironic uses; not always commands.
- Cambridge Dictionary, [no cap](https://dictionary.cambridge.org/dictionary/english/no-cap): emphasis on sincerity.
- IDEA.org, [nerf](https://www.idea.org/words/nerf), and Wiki Slang, [nerf](https://wikislang.com/term/nerf): balancing by weakening, with buff as the converse.

## Example: translation semantics

Input: `Swarm it on terrain. Mega cook the visuals. Scratch that: gameplay first. Lock in. No cap.`

The guide supplies task parallelism, high-effort work, correction, focused execution, and accurate reporting. The original sequence remains visible to the target agent, which should prioritize terrain and gameplay rather than treating the earlier visual instruction as irrevocable. No agent count or resource budget is manufactured.

## Tests

```bash
python3 -m unittest discover -s tests -p 'test_xqc.py' -v
bash runtime/smoke_test.sh
```

The first exercises converter semantics, CLI paths, and preservation of source. The second is the existing runtime regression script; it runs four existing sample workflows and can create `output/test_note.md`.

## Scope decisions and limitations

The XQC name is a reference to public prompting practices, not an affiliation. No runtime primitive was added and no existing command was redefined. The converter uses a local fixed vocabulary and generates a context-rich prompt, not a general natural-language parser or a guaranteed final interpretation. Future optional custom vocabularies or AI-assisted rewriting are possible directions, not current requirements. The workspace-level policies referenced by `REPO_POLICY_POINTER.md` were not accessible in the build environment; the patch is based on the supplied archive and inspected live GitHub tree/README, not an authorized workspace sync or remote modification.


## XQC Pack v0.2 — expanded internet vocabulary

The original 27 concepts and 79 aliases are retained. The expanded converter contains **97 concepts and 320 recognized aliases**. The groups below organize the additional vocabulary; they are not execution modes. No new runtime primitives, dependencies, or provider integrations were added. Definitions are original Murmur interpretations of conversational intent, not copied dictionary definitions. Some aliases are authored variants or familiar colloquial expressions, not independently sourced dictionary entries.


### Additional grouped vocabulary


#### Execution and momentum

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| full send | `full send`, `send it`, `all gas no brakes`, `go ham` | Proceed decisively with the requested work; intensity does not change scope or authorization. |
| speedrun | `speedrun`, `speed run`, `any% run` | Find the shortest functional route to the stated outcome without silently dropping required behavior. |
| grind | `grind it out`, `grind away`, `grind mode`, `farm it` | Work through the remaining repetitive tasks efficiently; batch or automate them when appropriate. |
| sweat | `sweat mode`, `tryhard mode`, `try hard mode` | Apply extra attention to the named difficult task rather than expanding unrelated work. |
| carry | `hard carry`, `carry the team`, `carry this` | Assign or perform the main blocking work with the most suitable available capability. |
| cracked | `cracked at`, `absolutely cracked`, `cracked developer`, `cracked agent`, `cracked` | In gaming slang this may indicate exceptional skill; preserve effective work or seek that capability if requested. Do not confuse with broken or pirated software. |
| pop off | `pop off`, `popping off`, `go off` | Recognize strong momentum or performance; continue the identified successful approach if requested. |
| wombo combo | `wombo combo`, `combo it` | Combine the named complementary techniques or components where they actually fit. |

#### Quality, praise and rejection

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| mid | `mid tier`, `mid at best`, `so mid`, `mid` | Treat slang usage as mediocre quality feedback; identify what should improve, without confusing it with a midpoint. |
| jank | `janky`, `jank`, `jankfest` | Address awkward, unstable or rough behavior in the indicated feature. |
| goated | `goated`, `goat tier`, `s tier`, `s-tier` | Recognize strong approval or a high quality target; preserve the specific successful properties. |
| peak | `peak design`, `peak fiction`, `absolute cinema`, `peak performance`, `this is peak` | Recognize strong approval or a high quality aspiration; preserve or improve the named qualities as requested. |
| fire | `straight fire`, `this is fire`, `that is fire`, `that's fire`, `banger`, `slaps` | Treat as enthusiastic approval of the specified result, not an instruction to trigger an action. |
| cooked praise | `you cooked`, `he cooked`, `she cooked`, `they cooked`, `bro cooked` | Normally expresses approval or success in slang; literal or explicitly negative context can change the meaning. |
| cooked failure | `we're cooked`, `i'm cooked`, `you're cooked`, `it's cooked`, `we are cooked`, `this is cooked`, `we're so cooked`, `we are so cooked` and other explicit subject + be + cooked forms | Failure or serious trouble in slang; distinguish literal and quoted uses. Bare cooked is ambiguous. |
| busted | `busted`, `bricked`, `clapped out` | May signal broken behavior or excessive power; use context to distinguish failure from imbalance and repair only the indicated issue. |
| clean | `clean af`, `clean as hell`, `crispy`, `buttery smooth` | Recognize a request or approval for polish, responsive behavior or visual clarity; preserve working functionality. |
| dogwater | `dogwater`, `dog water`, `hot mess`, `dumpster fire`, `hot garbage` | Treat as strongly negative quality feedback; find the specific causes and address them rather than echoing the insult. |
| based | `based take`, `based af`, `based` | May express approval of a view or approach; do not infer a new implementation requirement from praise. |
| pog | `poggers`, `pogchamp`, `pog` | Recognize excitement or approval; not an independent implementation command. |
| w or l | `big w`, `massive w`, `common w`, `big l`, `massive l`, `common l` | Interpret W as approval or success and L as rejection or setback when used as slang; check which result is being evaluated. |

#### Debugging and recovery

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| skill issue | `skill issue`, `skill diff` | Check whether the problem is a usability, knowledge or implementation issue; do not blame the user without evidence. |
| tilt | `tilted`, `on tilt`, `malding`, `rage quit` | Recognize frustration; identify the actual blocker, distinguish feedback from a stop instruction, and avoid speculative fixes. |
| so over | `it's so over`, `it is so over`, `we're done for`, `it's over` | Treat as a possible setback or failure signal; determine the actual state and recover if requested. |
| so back | `we're so back`, `we are so back`, `we're back`, `we are back` | Recognize a recovery signal; retain the successful state and resume the requested work. |
| diff | `agent diff`, `model diff`, `frontend diff`, `backend diff`, `performance diff` | Compare the identified capability or outcome; do not assume that the difference is caused by one component. |
| choke | `choked at the finish`, `choked it`, `choke point` | Inspect the last-stage failure or bottleneck and address its cause. |
| throwing | `throwing the game`, `hard throwing`, `you're throwing` | Identify behavior that undermines the stated objective and correct it if requested. |
| respawn | `respawn`, `run it back`, `try again from checkpoint` | Retry the specified operation from the appropriate existing state; preserve unrelated work. |
| lag | `laggy`, `lag spike`, `frame drops`, `stuttering` | Investigate the stated responsiveness or frame-time problem and measure where practical. |

#### Scope, direction and revisions

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| dial back | `dial it back`, `pump the brakes`, `chill out`, `slow your roll` | Reduce the specified effort, complexity or scope; keep unaffected requirements. |
| hard pivot | `hard pivot`, `switch it up`, `change course` | Redirect the named work to the new target, preserving unrelated approved decisions. |
| touch grass | `touch grass`, `get real`, `reality check` | Return to practical requirements or actual evidence rather than escalating speculative work. |
| rabbit hole | `rabbit hole`, `down the rabbit hole`, `rent free` | Recognize fixation or distraction; return to the requested objective unless exploration was requested. |
| hear me out | `hear me out`, `hold up`, `wait a sec`, `wait a minute` | Treat the following material as a possible correction, alternative or incomplete thought; consider the entire input before acting. |
| shelve | `put it on ice`, `backburner`, `back burner`, `shelve it` | Defer the named work; do not delete it or imply that it is completed. |
| yeet | `yeet it`, `yeet that`, `bin it`, `ditch it` | May request discarding the specified item; distinguish rejection of an idea from authorization to delete an actual file or resource. |
| nuke | `nuke it`, `nuke that`, `scorched earth` | May express desire for a substantial reset; identify exact scope and do not infer permission to destroy unrelated data. |

#### Communication, claims and evidence

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| yap | `stop yapping`, `quit yapping`, `too much yapping`, `yapping`, `yap session` | Recognize excessive speech or explanation; distill the stated intent or be more concise as requested. |
| tldr | `tl;dr`, `tldr`, `too long did not read` | Summarize the essential information without losing material decisions or requirements. |
| glazing | `stop glazing`, `quit glazing`, `glazing` | Avoid excessive praise; give specific, evidence-based assessment. |
| copium | `copium`, `huffing copium`, `cope harder` | Check whether a claim is rationalizing a poor result; report actual evidence and limitations. |
| hopium | `hopium`, `huffing hopium` | Distinguish optimism or aspiration from demonstrated results. |
| receipts | `show receipts`, `show me the receipts`, `where are the receipts`, `bring receipts` | Supply relevant evidence of the stated claim, such as actual outputs or test results. |
| cap | `that's cap`, `that is cap`, `all cap`, `straight cap`, `calling cap` | Treat as a challenge to a claim; verify and correct unsupported assertions. |
| for real | `for real for real`, `fr fr`, `deadass`, `on god` | Recognize emphasis on sincerity or seriousness; maintain accurate reporting. |
| sus | `sus`, `sussy`, `sus af` | Treat as suspicion or unexpected behavior; inspect the facts without assuming misconduct. |
| brainrot | `brainrot`, `brain rot`, `brainrotted` | May criticize repetitive, low-value or distracting material; identify the actual unwanted content or behavior. |
| backseat | `backseat gaming`, `backseating`, `backseat coding` | Recognize unsolicited micromanagement feedback; respect the requested division of responsibilities. |
| ratio | `ratioed`, `got ratioed`, `ratio this` | May indicate unfavorable reception or comparison; inspect the actual feedback rather than inventing a metric. |

#### Design and creative direction

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| giving | `it's giving`, `it is giving`, `it's got vibes` | Interpret the following description as an aesthetic or experiential reference, not a literal instruction. |
| vibe check | `vibe check`, `check the vibes` | Evaluate whether the indicated experience matches the stated design intent. |
| drip | `drip`, `dripped out`, `drip it out` | May refer to visual style or customization; use the specified aesthetic, not unrelated ornamentation. |
| rizz | `rizz`, `rizz it up`, `zero rizz` | May describe charisma or appeal; improve the specified presentation or interaction if requested. |
| glow up | `glow up`, `glow-up`, `give it a glow up` | Improve the indicated presentation or usability while preserving underlying functionality. |
| aura | `aura farming`, `aura points`, `negative aura` | May describe perceived presence or style; use explicit references to infer the desired experience. |
| main character | `main character energy`, `main character vibes` | Treat as a request or observation about prominence; apply only to the named focal element. |
| NPC | `npc energy`, `npc behavior`, `npc vibes` | May criticize generic or repetitive behavior; distinguish actual non-player characters from metaphorical feedback. |
| cursed | `cursed ui`, `cursed design`, `this is cursed` | Treat as feedback that the result feels awkward, strange or wrong; identify the concrete issue. |
| uncanny | `uncanny valley`, `uncanny vibes` | Identify the specific unnatural movement, appearance or interaction being criticized. |

#### Gaming mechanics and optimization

| Concept | Recognized phrases | Contextual prompt meaning |
|---|---|---|
| cheese | `cheese it`, `cheesing`, `cheese strat` | May suggest an easy workaround or unintended strategy; distinguish acceptable simplification from an exploit or requirement violation. |
| meta | `meta build`, `off-meta`, `meta strat`, `meta strategy` | Compare the established effective approach with alternatives in the stated context. |
| minmax | `min-max`, `minmax`, `min max`, `min-maxing` | Optimize the specified tradeoffs against the user’s actual priorities; retain required behavior. |
| power creep | `power creep`, `powercreep` | Inspect successive increases that undermine balance or constraints; adjust only the requested target. |
| oneshot | `one shot it`, `one-shot it`, `oneshot it` | Aim to finish the specified task in one pass when feasible; do not promise success without evidence. |
| rng | `rng`, `rngesus` | Distinguish random variation from repeatable behavior; investigate the actual source of nondeterminism if requested. |
| gatekeep | `gatekeeping`, `gatekeep` | May criticize unnecessary barriers to participation or use; identify the exact barrier and scope before changing it. |
| pay to win | `pay to win`, `pay-to-win`, `p2w` | Identify the stated paid advantage or dependency and assess its effect on the requested design. |
| smurf | `smurfing`, `smurf account` | May refer to an experienced player in a lower skill bracket; preserve the game-specific meaning if literal. |
| grief | `griefing`, `griefer` | Identify disruptive behavior affecting the named workflow or game; distinguish actual faults from figurative complaints. |

### Additional sources

The linked references substantiate general slang usage, not the technical mappings. Community definitions vary. Ordinary wording and original variants are included for practical prompting; not every alias was independently researched.

- [Urban Dictionary: cook / cooked](https://www.urbandictionary.com/define.php?term=cooked) — cooked praise/failure; contextual ambiguity; see also the cook entry below.
- [Urban Dictionary: cook](https://www.urbandictionary.com/define.php?page=6&term=Cook) — creative effort and approval.
- [Urban Dictionary: skill issue](https://www.urbandictionary.com/define.php?term=Skill+issue) — criticism of skill.
- [Urban Dictionary: janky](https://www.urbandictionary.com/define.php?term=janky) — rough or undesirable quality.
- [Urban Dictionary: goated](https://www.urbandictionary.com/define.php?term=goated) — high praise.
- [Urban Dictionary: full send](https://www.urbandictionary.com/define.php?term=Full+send) — commitment and intensity.
- [Urban Dictionary: cracked](https://www.urbandictionary.com/define.php?term=Cracked) — gaming skill; also other meanings.
- [Urban Dictionary: glazing](https://www.urbandictionary.com/define.php?term=glazing%2F) — excessive praise.
- [Urban Dictionary: based](https://www.urbandictionary.com/define.php?term=based) — approval, highly contextual.
- [Urban Dictionary: yapping](https://www.urbandictionary.com/define.php?term=YAPPING) — excessive talk.
- [Urban Dictionary: copium](https://www.urbandictionary.com/define.php?term=Copium) — coping/rationalization.
- [Urban Dictionary: rent free](https://www.urbandictionary.com/define.php?term=rent+free) — fixation.
- [Urban Dictionary: it’s giving](https://www.urbandictionary.com/define.php?term=It%27s+giving) — impression or aesthetic.
- [Urban Dictionary: rizz](https://www.urbandictionary.com/define.php?page=1&term=Rizz%2F) — charisma.
- [Know Your Meme: It’s So Over / We’re So Back](https://knowyourmeme.com/memes/its-so-over-were-so-back) — reversal from despair to optimism.
- [Know Your Meme: Malding](https://knowyourmeme.com/memes/malding) — gaming frustration.
- [Dictionary.com: mid](https://www.dictionary.com/culture/slang/mid) — mediocre quality.
- [Gaming slang glossary](https://senseos.gg/shop/articles/gamer-slang-glossary/) — speedrun, grind, cheese, RNG, tilt, lag, respawn, balance.
- [Gaming slang and team callouts](https://squads.live/gaming-slang-and-team-callouts-explained) — carry, diff, tilt, off-meta.
- [Streamer slang glossary](https://giveupinternet.com/blog/streamer-slang-glossary/) — W/L, poggers, copium, hopium, malding.
- [Gaming glossary](https://xpguides.com/guides/gaming-glossary/) — meta, farming, cheese and speedrun.

### Example: broad slang in a development request

```text
Full send on gameplay. The menu is mid and janky. Stop glazing.
Min-max load times; speedrun the first playable build.
Scratch that: no shortcuts on controls. It’s giving mobile game.
Glow up the UI without changing gameplay. We’re cooked on frame drops.
Show receipts. No cap.
```

The receiving agent interprets scope, resolves corrections and distinguishes praise or frustration from implementation directives. The local converter itself still emits a contextual phrase guide and verbatim source, not a resolved implementation plan.


## XQC Pack v0.3 — repair and spoken intent

- v0.3 introduced additional cooking vocabulary. Its standalone cooked failure alias was incorrect and is superseded by v0.4 below.
- Additional transcript-derived expressions include `macro-tasking`, `mass swarming`, `lock it in`, `half-playable`, `one-shotted`, `stop thinking and start doing`, and `hold on`. The latter can be a correction cue or filler; the receiving agent must interpret it in context.
- The compiled longest-phrase matcher emits each concept once while retaining the entire source in order. The receiving agent resolves references and corrections. The converter does not independently synthesize a final technical specification or call a model. The prompt instructions are shorter and retain the requested scope.
- Redirected stdin and stdout use UTF-8; UTF-8 BOM text files and piped input are accepted. Tests explicitly decode subprocess output as UTF-8. Interactive terminals retain their native encoding. Windows PowerShell 5 users should set `$OutputEncoding = [System.Text.UTF8Encoding]::new($false)` for non-ASCII native stdin pipelines; PowerShell 7 ordinarily uses UTF-8. The shell regression script is distributed with LF endings; if a Windows editor converts it to CRLF, restore LF.
- Local tests: 23 converter methods passed (including CP1252 environment reproduction, Unicode, BOM and spoken corrections); the four original runtime examples passed under Linux. Actual Windows Python and WSL execution remain owner-side tests.

### Proposed voice input (not implemented)

The supplied long-form Unreal Engine stream, 0:51–2:29, describes three separate pedal operations: hold F19 to record, release to stop, F20 to submit, F18 to discard. It also describes global operation and dissatisfaction with overengineered workarounds. The supplied highlights, 6:12–7:59, demonstrate a specific correction to the blueprint requirement while retaining the car objective. The first Roblox stream, 11:54–12:05, distinguishes a palm-tree-shaped road layout from literal palm trees. These examples motivate preserving target references and chronological corrections, rather than blindly substituting words.

Proposed architecture: microphone or existing dictation interface -> speech-to-text -> editable transcript -> existing XQC converter -> user-selected agent. Start with manual submission and cancellation; optional push-to-talk and configurable global hotkeys/pedals can follow. Keep the raw transcript, avoid sending partial speech as a finished prompt, and do not silently change or execute requirements. Explicit corrections supersede only the relevant preceding instruction. A future optional semantic pass could use an existing configured model to output a concise resolved prompt; no provider, speech library, microphone capture, hotkey service, or new dependency has been added by this patch.

## XQC Pack v0.4 — contextual cooking semantics

- Bare `cooked` is ambiguous and no longer emits a failure hint. `you cooked there` normally indicates approval. `we’re cooked`, `I am cooked` and related explicit subject + be + cooked forms indicate failure in slang; `overcooked` indicates failure or excess. Literal, quoted and negated language remains contextual.
- 99 concepts and 396 distinct phrase aliases. Compiled matching and original chronological input are retained. No speech capture or independent semantic distillation added.
- 26 converter test methods and the original four-command runtime smoke test passed locally on Linux. Windows and WSL execution require the owner-side run.

## XQC Pack v0.5 — contextual intent distillation

The optional `--mode distill` produces ordered technical instructions rather than a full glossary and duplicate transcript. It uses the existing Python runtime environment, without external calls or new dependencies. The default `auto`, `slang`, and `murmur` modes retain their existing behavior. The 99 concepts and 396 aliases remain available in lexical mode and as context for unresolved wording in distill mode.

```powershell
python runtime/xqc.py --mode distill --text "Swarm it. Swarm it really hard. Mega cook the cars. Actually, forget the cars. Lock in on gameplay. We're cooked on frame rates. AI, you cooked on the terrain, though."
```

Supported local resolutions:

- Simple swarm, mega cook, lock in/full send, glow up, min-max, and scuffed-defect directives with straightforward targets.
- Adjacent identical recognized instructions; adjacent swarm requests with the same target retain the stronger requested effort.
- Standalone correction cues (`scratch that`, `forget that`) targeting the immediately preceding recognized action; named retractions only when the named target matches that action. Withdrawn occurrences are listed separately and are not active instructions; a later reissue remains active.
- Subject-specific cooking praise and failure, explicit overcooking, and reporting instructions (`no cap`, `show receipts`, `stop glazing`). Bare cooked is not classified as failure. Obvious literal cooking language, negations and questions are retained rather than turned into commands.
- Unrecognized, compound, mismatched or ambiguous instructions retain their source wording in order, with lexical hints as applicable. Quotes, code and recognizable structured documents fall back to the established lexical conversion. Use auto mode for executable Murmur documents.

This is intentionally limited contextual translation, not general natural-language understanding. It does not infer agent counts, execute work, resolve arbitrary pronouns, or decide that a compound instruction should be deleted. Ambiguous corrections must be interpreted in context by the receiving agent. Keep the original transcript separately when an exact record is needed; distill mode does not reproduce the entire source. Voice capture and AI-assisted semantic translation remain deferred.

Verification: v0.4 passed 26/26 Windows tests and the original WSL regression in the owner's reported local run. v0.5 passed 38/38 converter tests (12 added methods) and the original four-example smoke script in the Linux build environment. Windows/WSL v0.5 testing is performed by the one-command installer; it has not yet been run there.

## XQC Pack v0.6 — long-form speech preparation

The optional `--mode speech` accepts already-transcribed dictation (text or UTF-8 file/stdin). It reuses the v0.5 distiller after a narrow speech normalization pass. No microphone, speech recognition model, API, provider, or new dependency is required. Existing `auto`, `slang`, `murmur`, and `distill` modes retain their behavior.

```powershell
python runtime/xqc.py --mode speech --text "Um, swarm it, swarm it really hard. Uh, mega cook the cars. Wait, actually, forget the cars. Lock in on gameplay."
python runtime/xqc.py --mode speech dictation.txt
```

- Recognize leading hesitation fillers (`um`, `uh`, `erm`, `er`) and filler-only turns; do not blanket-remove ordinary words such as `like`, `just`, or `okay`.
- Consolidate explicit comma-separated repeated swarm directives and retain stronger requested effort. Reuse v0.5 chronological handling of simple named and immediate corrections. Treat comma-separated discourse cues before an explicit correction as introductory speech, not separate requirements.
- Retain independent pause cues, negations, questions, ambiguous targets, and unresolved corrections. Preserve input containing quotes or structured content using the existing fallback. Retain unpunctuated clauses with recognized embedded directives instead of guessing their boundaries.
- Recognizable speaker labels, timestamp lines, or dialogue markers select a recorded-transcript prompt containing the original text rather than treating all speakers as the operator. This is marker recognition, not speaker identification or diarization.
- Keep `you cooked` as contextual praise, subject-plus-be phrases such as `we're cooked` and `I'm cooked` as failure in slang, and bare `cooked` ambiguous. Preserve literal and negated language.

The normalization is deliberately narrow. Arbitrary transcription errors, cross-sentence references, unmarked dialogue, and complex or unpunctuated speech still require contextual interpretation. Save the original transcript if exact wording matters. No automatic task execution, live microphone input, global hotkey, or semantic-model integration is included. Future voice input can supply text to this existing interface.

Verification: the owner reported v0.5 passed 38/38 Windows converter tests and the original WSL smoke script (both exit codes zero). v0.6 passed 47/47 converter methods (nine new speech tests), including a 300-instruction chronological input, and the original four-example smoke script in the Linux build environment. The v0.6 Windows installer itself has not yet been run on the owner's machine.


## XQC Pack v0.7 — optional AI-assisted semantic translation

The owner reported that v0.6 passed 47/47 Windows converter tests and the original WSL runtime smoke script, both with exit code zero. v0.7 extends the delivered source without changing the existing offline modes or executable Murmur DSL.

Use `--mode ai` with an existing local or remote model server that supports the Chat Completions request/response format. The endpoint is the full URL, not a base URL; the model identifier must match a model available at that endpoint. No provider is selected automatically. The following PowerShell example assumes a compatible local server is already running on port 1234 and has a model named `YOUR_LOADED_MODEL`; replace those values as appropriate.

```powershell
python runtime/xqc.py --mode ai --endpoint http://127.0.0.1:1234/v1/chat/completions --model YOUR_LOADED_MODEL --text "Mega cook the cars. Actually, keep the cars but forget the blueprints. We're cooked on frame rates. AI, you cooked on terrain."
```

The same mode supports an input file, UTF-8 redirected stdin, or `--text`. For repeated use, the endpoint and model can be supplied with environment variables `MURMUR_AI_ENDPOINT` and `MURMUR_AI_MODEL`; explicit CLI values override those variables. If the server requires bearer authentication, set `MURMUR_AI_API_KEY` in the environment. Do not include credentials in dictated source text. `--timeout` controls the request timeout (default 120 seconds).

Python callers can use `semantic_translate(source, endpoint=..., model=..., api_key=..., timeout=...)` directly. All existing `convert(source, mode)` interfaces are preserved.

### Translation behavior

- The AI receives one request containing the original input in chronological order, one deduplicated set of relevant vocabulary hints, and a translation-only instruction. No second full copy of the input is added as a local draft. It returns the model's text as the proposed technical prompt.
- The translation instruction asks the model to distinguish praise, criticism, questions, literal and negated language, speaker attribution, and corrections. It preserves the approved cooking semantics, quantities, requirements and constraints, and asks for unresolved ambiguities to be retained rather than guessed.
- The translator does not execute the returned prompt, invoke an agent, or provide tools to the model. A remote endpoint receives the supplied source and hints when AI mode is explicitly used. Offline conversion makes no model requests.
- Failed HTTP requests, connection failures, malformed responses, missing configuration and incomplete model outputs are reported as errors. There is no silent provider selection or fallback, and no automatic retries. Offline modes remain independently usable.

This is a model-assisted translator, not a guarantee of correct semantic interpretation. Output quality, latency, context limits and cost depend on the selected model/server. Review the translated prompt before supplying it to an execution agent. Microphone capture, speech recognition, hotkeys, agent delivery, and provider-specific integrations remain outside v0.7.

### Verification

54/54 converter test methods passed in the Linux build environment (47 existing, seven additional AI-mode tests). A local HTTP test server exercised actual CLI stdin, JSON transport, environment configuration, bearer header and Unicode response handling. Simulated failures and offline isolation were tested. The existing four-example runtime smoke script exited zero. The HTTP test server returns a predetermined response; these tests do not establish live model semantic quality. No live model, external provider, Windows installer, or WSL execution of v0.7 was tested in the build environment.
