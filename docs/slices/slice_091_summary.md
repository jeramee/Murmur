# Slice 091 — Direct dictation and Codex CLI

Reconstructed v0.9.1 preview from the owner-provided v0.9.0 source archive. Existing DSL, skills and translation modes retained. Direct mode uses existing deterministic distillation without the prompt header or skill expansion. Unknown wording and structured/quoted/recorded material are retained; resolved withdrawals are labeled. Engineering Mode retains the Voice Desk review workflow.

Handy: custom provider http://127.0.0.1:7335/v1, model murmur-direct, template ${output}. Assign Ctrl+Space to Transcribe with Post-Processing; assign a separate free shortcut to raw transcription. Focus Codex composer and use the existing paste method. Leave Auto Submit off initially. For Engineering Mode use raw transcription at http://127.0.0.1:7335/review.

Optional native queue: stop bridge and run `python runtime/handy_bridge.py --codex-thread "ACTUAL_SESSION_ID"`. For WSL add `--codex-wsl-distro eMachination_Factory`; optionally specify `--codex-executable`. Select murmur-codex in Handy, disable paste and Auto Submit to avoid duplicate delivery. Queue targets the configured session regardless of focus. Queue acceptance is not execution. On failure or timeout inspect session before retrying. MCP registration is separate and optional; existing MCP tool accepts direct mode.

Build tests: 8 direct, 6 bridge, 3 review, 9 speech passed; 1 optional MCP stdio skipped (SDK absent). Queue subprocess simulated; Windows installer, real Codex queue, Handy and WSL transport untested. External workspace policy files referenced by REPO_POLICY_POINTER.md were not supplied; no remote repository changes made. The installer applies only changed files and starts the bridge after focused tests.
