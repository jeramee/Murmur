# Voice command development roadmap

**Status: configurable recognition and text boundaries implemented.** The Voice Desk can select the Mentat Protocol v1 or Street Protocol preset and persist phrase edits. The bridge recognizes exact configured phrases on Handy's existing `/v1/chat/completions` post-processing path before XQC processing. Paragraph and prompt-section phrases return text boundaries through Handy's existing response/insertion path. This has bridge HTTP fixture coverage; actual desktop insertion remains unverified. Other recognized actions remain inert.

## Planned capabilities

- Optional continuous dictation, while retaining Handy's existing push-to-talk behavior.
- Configurable spoken-command presets and user-editable phrases. The Mentat and Street defaults and edits to their phrases are implemented. These presets are not hard-coded limits; adding user-defined presets and mappings remains future work.
- Separate pause/resume from a complete stop. Pausing retains a session for later continuation; stopping ends it.
- Paragraph boundaries and prompt-section boundaries, so dictated content can be structured before submission.
- A correction mode for revising the most recent dictated text without confusing the correction with new content.
- Exact configured phrase recognition before insertion is implemented for paragraph and prompt-section actions on the existing bridge post-processing path. Other actions are deliberately not executed yet.
- Explicit submission to the AI interface selected by the user, with protection against accidental submission. A command must be clearly recognized as the configured submit phrase; uncertain matches should remain text or request review, never submit implicitly.
- Integration through the existing Handy capture path and Voice Desk review flow. The existing push-to-talk path remains available.
- Experimental delivery through the existing Codex CLI queue route and future harness targets. Codex queue acceptance is not evidence of session execution.
- Future harness discovery is planned work only. No automatic discovery, new adapters, authentication, or orchestration are provided by this roadmap.

## Approved presets

Both approved presets are available for configuration and phrase recognition; they are not hard-coded limitations. Users can edit each action phrase. Adding entirely new presets or action mappings remains future work, and the approved action meanings below require owner approval to change.

### Mentat Protocol v1 — Approved

| Spoken command | Action |
|---|---|
| Initiate computation | Start listening |
| Suspend computation | Pause listening |
| Resume computation | Resume listening |
| New quadrant | Paragraph break |
| New sector | New prompt section |
| Copy transmission | Submit to AI |
| End transmission | Stop session |
| Revise projection | Correction mode |

### Street Protocol — Approved

| Spoken command | Action |
|---|---|
| Open the block | Start listening |
| Lay low | Pause listening |
| Back in business | Resume listening |
| Cut a new verse | Paragraph break |
| Next hustle | New prompt section |
| Send the package | Submit to AI |
| Close up shop | Stop session |
| Run that back | Correction mode |

## Current implementation status

| Capability | Status |
|---|---|
| Mentat and Street preset selection, phrase overrides, and persistence | Implemented in Voice Desk configuration and covered by functional tests; live UI use in an installed application is not verified by this slice. |
| Exact phrase matching with case and surrounding punctuation tolerance; stable action identifiers | Implemented and tested as a deterministic function. It does not execute the identified action. |
| Paragraph and new prompt section commands | Implemented before route processing on the Handy bridge response path. Paragraph break returns two line feeds; new prompt section returns a Markdown horizontal rule (`---`) surrounded by blank lines. Actual insertion by Handy into a focused desktop field is unverified. |
| Start, pause, resume, stop, correction, and submit command execution | Recognized identifiers remain inert. No microphone lifecycle, correction, or AI submission behavior is connected. |
| Handy capture, transcription, and push-to-talk | Implemented; live use has been owner-tested in the existing installation. This does not verify continuous command sessions. |
| XQC route processing and ordinary text response | Implemented and covered by bridge tests. |
| Voice Desk review interface | Implemented and covered by existing tests; end-to-end overlay and desktop behavior are host-dependent. |
| Focused-application text insertion | Performed by Handy; owner reported it working in the existing installation. It is not performed by bridge unit tests. |
| Optional `murmur-codex` queue route | Implemented behind explicit bridge configuration and tested with mocked CLI transport. Live target-session execution remains unverified. |
| Owner acceptance of boundary insertion in a live Handy and focused application session | Required; not tested by bridge fixtures. |
| Continuous dictation, microphone pause/resume/stop handlers, correction mode, guarded spoken submission, and AI submission | Planned only. |
| User-defined new preset creation and action mappings | Planned only; the implemented UI edits phrases in the two approved presets. |
| Automatic harness discovery and new harness adapters | Future work only. |

## Safety and interaction requirements for implementation

The bridge calls the recognizer before XQC processing for Handy post-processing requests. Only `paragraph_break` and `new_prompt_section` are consumed and replaced with plain-text boundaries. Review requests, bridge bypass mode, Codex queue requests, and non-boundary action identifiers do not execute voice commands. Future integration must preserve ordinary dictation, distinguish uncertain matches, make pause and stop visibly different, and require explicit authorization before delivery. When recognition is uncertain, it must not submit.

Implementation should extend the existing Handy capture and Voice Desk path rather than replacing working push-to-talk or adding a second dictation stack. Codex CLI delivery remains optional and experimental; other harness connections and harness discovery are future work.
