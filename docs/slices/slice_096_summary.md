# Slice 096 — Adaptive personal vocabulary (Murmur Learn)

## Behavior

Murmur's portable learning skill directs a configured receiving AI to record clear, reusable expressions established by the user. Learning does not train the speech model, change the Handy integration, run a new background service, or require a separate vocabulary per harness.

The shared repository file is `references/user_vocabulary.md`. Windows and WSL harnesses may use the same physical file through their respective paths. The file is initialized only when absent, is not included in the patch, and is not overwritten by initialization. The existing shipped references are unchanged. The existing explicit reference-promotion tool remains available with its previous default destination.

- Exact standalone expressions can be learned from a clear user definition or correction and resolved locally on subsequent requests. Case, whitespace and terminal periods/exclamation marks are normalized. Unknown phrases are not learned simply because they occurred. Plain mode remains verbatim.
- Contextual entries are guidance, not automatic replacements. A whole-expression match with a contextual entry invokes the receiving AI's reference fallback, even if a global exact meaning or an XQC rule also exists. Existing deterministic XQC conversion retains precedence otherwise. Embedded expressions in longer speech are not blindly substituted; their interpretation can be delegated to the agent.
- Duplicate definitions do not grow the vocabulary. Conflicting exact definitions are reported instead of silently overwritten. Different established contextual meanings can coexist.
- The fallback includes the personal vocabulary and portable skill paths and the skill instructions. A receiver must actually have access to the repository or configured MCP server to learn. The receiving model, not the local rule engine, decides whether a meaning is established. No new authorization is implied by a learned definition.
- Personal vocabulary is covered by an added entry in the existing ignore file; manually exclude it when making distributable source archives if it should remain private.

## Apply on Windows

Stop the old bridge and the existing Murmur MCP process before replacing files, then run in PowerShell:

```powershell
Set-Location -LiteralPath 'C:\000_OpenClawOwnedWorkspace\repos\Murmur'
Expand-Archive -LiteralPath "$HOME\Downloads\Murmur_Slice096_Adaptive_Vocabulary_Patch.zip" -DestinationPath (Get-Location).Path -Force
python runtime/intent_reference.py init
python -m unittest discover -s tests -p test_v096_learning.py -v
```

Restart the bridge with its existing arguments (default: `python runtime/handy_bridge.py`); reconnect/restart configured MCP clients to discover the new tool. If the ZIP was saved somewhere other than Downloads, use that actual location.

## Optional native skill discovery

The fallback already embeds the learning procedure. For native discovery outside Murmur, install the same portable skill in the relevant configured harness. Native user-level locations: Codex `~/.agents/skills`, Claude Code `~/.claude/skills`. See https://developers.openai.com/codex/skills and https://code.claude.com/docs/en/skills.

Windows PowerShell from the Murmur repository (choose only the harnesses installed on this machine):

```powershell
$repo = (Get-Location).Path
$skill = Get-Content -Raw -Encoding UTF8 -LiteralPath '.\skills\murmur-learn\SKILL.md'
$skill += "`n`nInstalled shared Murmur repository: $repo`n"
$target = Join-Path $HOME '.agents\skills\murmur-learn'
New-Item -ItemType Directory -Path $target -Force | Out-Null
Set-Content -LiteralPath (Join-Path $target 'SKILL.md') -Value $skill -Encoding utf8
# For Claude Code, if configured:
$target = Join-Path $HOME '.claude\skills\murmur-learn'
New-Item -ItemType Directory -Path $target -Force | Out-Null
Set-Content -LiteralPath (Join-Path $target 'SKILL.md') -Value $skill -Encoding utf8
```

WSL, from the Linux user account that runs the harness (choose only the configured harness):

```bash
repo=/mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur
target="$HOME/.agents/skills/murmur-learn"
mkdir -p "$target"
{ cat "$repo/skills/murmur-learn/SKILL.md"; printf '\n\nInstalled shared Murmur repository: %s\n' "$repo"; } > "$target/SKILL.md"
# For Claude Code, if configured:
target="$HOME/.claude/skills/murmur-learn"
mkdir -p "$target"
{ cat "$repo/skills/murmur-learn/SKILL.md"; printf '\n\nInstalled shared Murmur repository: %s\n' "$repo"; } > "$target/SKILL.md"
```

Other configured receivers can consume the Markdown skill through the prepared prompt or their own supported skill mechanism. All should use the same actual repository or its MCP server, not private duplicate dictionaries. Native discovery depends on the harness and may require a new session.

## Operational example

Teach an actual expression in a configured AI session by telling the AI what it means. For example, for test purposes only: "When I say lattice pass, I mean inspect graph connectivity without changing source. Learn this in Murmur." The skill should call the registered `murmur_learn_expression` tool (or invoke the same repo's CLI, `python runtime/intent_reference.py learn "lattice pass" "Inspect graph connectivity without changing source."`). The next standalone dictation of that expression should resolve to the saved meaning; a distinct contextual meaning can instead be saved with `--context "CAD"`. This example is not preloaded.

Inspect `references/user_vocabulary.md` or run `python runtime/intent_reference.py read` to see stored definitions. Unknown dictation does not itself write anything. If Handy emits no text at all, Murmur cannot recover the missing audio; this slice operates on returned transcription only.

## Verification

Implemented against the locally reconstructed Slice 095 source (owner reported operational success on Windows).
- Targeted functional tests: 5 passed.
- Relevant regressions: 27 passed (intent reference, skill catalog, Slice 094 pipeline and Slice 095 reference routing).
- Total: 32 passed, zero failures or skips.
- Actual MCP stdio protocol learning followed by a new CLI process verified persistent shared learning. SDK emitted a non-failing settings warning. Local HTTP regression and existing delivery mocks passed. No live model, real Codex queue delivery, Windows installation, WSL native skill discovery, or external agent's independent learning behavior was tested.
- The owner-side live repo and external OpenClaw policy files were unavailable in this environment. No owner machine files were modified.
