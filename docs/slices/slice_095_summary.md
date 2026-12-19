# Slice 095 — Engineering Mode reference routing repair

Owner operational evidence: the transcription "fifteen Blah Blah Blah. nonsense BLA" returned a normal XQC distillation draft while status correctly indicated that no exact reference match was found. Reproduced against the tested Slice 094 source before editing.

Cause: the v0.9.4 bridge only invoked the full fallback when its noise/slang assessment detected specific clues; a lookup miss itself was not sufficient.

Repair: the Engineering Mode UI explicitly identifies review requests. If the local lookup returns unresolved and the assessment has not already produced a fallback, use the existing approved Untranslatable Expression formatter and reference paths. Preserve raw text and local draft. Clarify that a lookup miss is not evidence of nonsense; normal words and identifiers should be preserved by the receiving agent. Explicit engineering MCP resolve-or-wrap and CLI dispatch modes behave the same way. Resolved expressions, existing partial fallback, Plain mode, structured document mode, and ordinary standard Direct Dictation without review retain their existing behavior. No automatic AI calls, queue delivery or reference edits are added.

The prompt points to the actual packaged files (Windows absolute paths on Windows, conventional WSL mount hints and relative paths); it instructs the receiving agent to consult them. It does not open the files in an external AI or claim that the receiving agent has access. If recognized expressions are translated but a separate unfamiliar expression is retained without detectable clues, existing partial detection limits still apply.

Tests: five new functional tests passed; 18 relevant regressions passed (v094 pipeline 7, Voice Desk 3, Direct 8). Total 23 passed, zero failed or skipped, including real local HTTP and MCP protocol checks. The served JS was checked for review request wiring; actual browser rendering, Windows extraction, Handy and live Codex delivery were not tested. No code in the core translator, reference files or DSL changed. Prior external OpenClaw workspace policies remain unavailable. No remote or owner-side files changed.

Install while bridge is stopped from the Windows repo:
    Expand-Archive -LiteralPath "$HOME\Downloads\Murmur_Slice095_Reference_Routing_Patch.zip" -DestinationPath (Get-Location).Path -Force
    python -m unittest discover -s tests -p test_v095_reference_routing.py -v
    python runtime/handy_bridge.py
Refresh the Engineering Mode page (Ctrl+F5) and retry the original transcription. Expect reference consultation instructions and the Windows repository's docs/murmur-intent-reference.md path.
