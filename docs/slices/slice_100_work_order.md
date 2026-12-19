# Murmur XQC — Slice 100: GABVS Lite adoption and portable recovery

Date: 2026-12-17 | Action: owner-authorized source preservation, native consumer adoption and portable packaging. No new application functionality. Execute in the existing Codex session against the live Windows/WSL files. Do not install more application code or dependencies. The work order is not an installer or a claim that the work is complete.

## 1. Current checkpoint

Murmur's local translator, unresolved-expression reference routing and adaptive vocabulary were developed through 096; native Handy overlay 098 and direct insertion were owner-tested. Handy raw is Ctrl+Space (pink); Murmur is Ctrl+Shift+Space (green). Owner reported both working after a temporary interruption. Keep this behavior intact. Slice 099 deployment instructions exist, but the actual optimized release build and launch have not been confirmed in the supplied record.

Live roots (confirm existence, do not recreate missing repos):
- Murmur: `C:\000_OpenClawOwnedWorkspace\repos\Murmur` / `/mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur`
- Patched Handy: `C:\000_OpenClawOwnedWorkspace\repos\Handy_Murmur_098\Handy-main` / `/mnt/c/000_OpenClawOwnedWorkspace/repos/Handy_Murmur_098/Handy-main`
- Factory GABVS Lite: `/home/jeramee/eMachination_Software_Factory/GABVS_Lite` in `eMachination_Factory` (confirm actual installed operational launcher).
- Expected 099 release: `Murmur/deployment/Handy_Murmur_099/handy.exe`.
- Existing backup drive: `D:\eMachination_Backups` / `/mnt/d/eMachination_Backups`; proposed Murmur-specific destination `Murmur` below it. Prefer the existing configured Murmur backup location if one exists; do not write to Downloads.

Inspect live AGENTS.md and referenced workspace policies. Read existing deployment script, local GABVS help and installed consumer documentation. Do not restore old uploaded source over live work. Use the installed, current approved GABVS Lite distribution, not historical design ZIPs.

## 2. Exact next target

Create one recoverable pre-change source checkpoint containing both current source trees; adopt GABVS Lite as a Murmur-local consumer using its native operation; then publish one portable development package that can be extracted independently and used to produce a later version without depending on the original source paths. If the compiled 099 release exists, include that actual executable, DLLs and application resources via the native application-runtime-included profile. Embed the actual GABVS operational distribution/launcher through native consumer adoption and native portability, not its entire Factory development repo. Keep ordinary dictation independent of GABVS; packaging is manually invoked by owner or Codex.

## 3. Why it is next

Murmur now spans two source roots and a Windows runtime. A bridge-only archive cannot reconstruct the native green overlay; a binary-only copy cannot build the next version. A source backup before adoption and a portable package after adoption make it recoverable without new product features or another backup engine. Native GABVS commands control exact packaging syntax and membership. The current owner policy supersedes historical hash/gate proposals.

## 4. Repo files and package boundaries

- Native consumer-owned files actually created by GABVS (typically gabvs.json, native launcher, operational distribution; use actual names), canonical artifacts/ and New_Build/.
- Existing Murmur runtime/, docs/, references/, skills/, tests/, examples/, top-level source and configuration templates, LICENSE, deployment/Deploy_Murmur_099.ps1 if present.
- Handy source: patched Rust, TS/CSS, overlay test and normal build definitions, Cargo.lock, bun.lock, resources including source VAD assets and licensing. Preserve hidden build/config source files. Include both entire maintained source trees, not merely the overlay diff.
- Runtime: existing optimized 099 exe, staged DLLs, tray assets and VAD, license. Include only if actually available; generated build trees and developer caches are not application runtime.
- Restore notes and a relative-path launch/build invocation referencing both packaged source roots. If needed minimally adjust existing 099 deployment script defaults to resolve from the extracted root; keep explicit overrides, actions and existing live behavior. Alternatively document passing its existing -HandySource and -MurmurRepo parameters explicitly; prefer this over creating another launcher.
- Personal vocabulary is owner data: preserve existing references/user_vocabulary.md privately in the recovery source backup if present; exclude from a shareable development portable unless explicitly selected. Do not seed or modify it. Preserve a nonsecret Murmur settings recipe: custom OpenAI-compatible endpoint http://127.0.0.1:7335/v1, model murmur-direct, selected prompt literal `${output}`, post-processing enabled, raw ctrl+space, Murmur ctrl+shift+space. Review-only / no automatic submit.
- Do not include real provider keys, full Handy settings_store.json, history.db, audio, transcripts, or downloaded speech model weights by default. Record the actual selected model name and available model-location requirement without copying credentials. Downloaded models and private state are optional separate recovery scope, not required for this slice.
- Omit .git, node_modules, virtual environments, caches, target/, dist/, logs, prior artifacts/backups, prior portable packages, generated transcribe-libs from source backup, and redundant runtime copies. Retain required source assets. The native package should include actual release DLLs only once.
- Central GABVS implementation, other consumers, stock installed Handy and live settings are out of scope.

## 5. Open / inspect (WSL)

```bash
cd /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur
pwd
ls -la
cat REPO_POLICY_POINTER.md
ls -la /mnt/c/000_OpenClawOwnedWorkspace/repos/Handy_Murmur_098/Handy-main
ls -la /home/jeramee/eMachination_Software_Factory/GABVS_Lite
type -a gabvs || true
test -f deployment/Handy_Murmur_099/handy.exe && ls -lh deployment/Handy_Murmur_099/handy.exe
df -h /mnt/c /mnt/d
```

Read the actual native launcher, local configuration and installed CLI help for add/adoption, backup, portable, runtime profiles, and activity capture. Read relevant live policy files. If user has already adopted Murmur, reuse it. Confirm native project-root semantics and exclusions. Do not invoke an arbitrary older Windows bootstrap just because it exists. Do not assume a WSL-native GABVS executable runs on Windows; record the GABVS runtime OS and access prerequisites.

## 6. Exact implementation / operations

1. Preserve source before changing any consumer configuration or deployment script. Use the existing GABVS native source backup operation against both roots if supported without adoption; otherwise make one ordinary pre-adoption source archive containing both trees, with the exclusions above, at the configured backup destination (proposed /mnt/d/eMachination_Backups/Murmur). This ordinary archive is a clearly labeled recovery checkpoint, not falsely reported as GABVS output. Keep paths distinct inside it. Check that it can recover the actual patched Handy source and Murmur source.
2. Adopt the approved GABVS Lite operational release into the existing Murmur root via its documented native consumer operation (historical guide describes add --target; confirm installed help). The owner authorizes this project-local adoption and the portable package, not upgrades to Factory or other consumers. Preserve existing files and functionality. Use native configuration to identify project, source selection, build/test operations only if necessary (existing native scripts, not invented commands). Do not introduce new hashes, manifests, checksum gates, source pinning or verification infrastructure. If installed native code still imposes an unapproved custom hash requirement, report the exact blocker; do not reintroduce it, bypass it or modify central GABVS in this slice.
3. Make the portable membership include both source trees. If native GABVS supports additional authorized source roots directly, bind the exact external Handy source using that mechanism and document the extracted layout. Otherwise use a temporary combined source staging root under the Murmur backup destination, with sibling Murmur and Handy source (for example Handy source under Murmur/sources/Handy-main within the staging root), using a native consumer binding for the staging root as required. Copy only maintained source; include native GABVS operational membership through the supported native package operation. Exclude staging/output from subsequent source collection. Do not move the live Handy fork, leave a permanent duplicate source tree, or invent a second packager. If the native engine cannot package the combined root, preserve the source archive and report that portable packaging is blocked.
4. If 099 has been built, include its actual staged release in the native portable application-runtime option, with GABVS operational runtime appropriate to the chosen supported platform. If absent, produce the source/GABVS-runtime portable now and explicitly label Windows release absent. Do not install build dependencies or start a new release build automatically. Existing 099 build can be performed separately when owner chooses and sources are preserved. Do not pass a guessed portable flag or pretend a missing executable is included. Store the native package in canonical New_Build/ or configured backup destination; if relocation to D: is needed, use the native output option or move the one final archive, recording its actual path. No duplicate permanent package.
5. Provide extraction instructions with explicit relative roots. For example, once the actual layout is confirmed, run the existing 099 PowerShell script with -HandySource and -MurmurRepo pointed at extracted directories, not its defaults. For launch use -Action Launch with the same root overrides, if the deployment script and staged exe are present. Do not register startup, modify live Handy settings or migrate global user state. Document existing prerequisites (Python, Windows runtime dependencies, selected speech model; Rust/Bun/MSVC/CMake/Vulkan for rebuild, WSL for WSL GABVS as applicable). A Windows executable bundled with Linux GABVS is not a native Windows-only packager.
6. Preserve actual current work activity using the existing native GABVS request capture when available. Report actual archive location or capture limitation. Keep the established last-three activity archive preference, but do not delete existing backups or unique recovery points in this slice. No automated retention policy or scheduler.

## 7. Exact functional recovery test

Operational test, no product regression suite unless application code actually changes. Extract the produced native portable into a fresh directory distinct from both live source trees. Verify both recovered source roots contain actual Murmur bridge/reference/skill files and modified Handy native+frontend overlay files, with build definitions and GABVS native consumer launcher/config. From the extracted Murmur root run:

```bash
python3 runtime/handy_bridge.py --help
python3 -m unittest discover -s tests -p test_direct.py
```

Use the existing relevant test file only if present and confirm its purpose; if the live version changed, select the actual existing direct-translation test instead. Record actual counts. Execute one native GABVS help/inspect operation from extracted layout and demonstrate it targets the extracted root, not the original. Demonstrate one successor source-only package from restored root using the native command if supported; treat this output as temporary test output, not a second permanent backup. Do not claim standalone GABVS readiness if its interpreter or tooling is missing.

If actual compiled release is included, confirm exe, DLLs and required runtime resources are extracted. Functional GUI recovery requires the owner/Windows environment; test raw and Murmur takes in a text editor (same words: "Swarm the city.") after quitting other Handy instances and using the extracted bridge, with no changes to global settings except explicit owner-approved configuration. Expected raw unchanged, green route "Parallelize independent work on the city where useful; coordinate results." If GUI is unavailable or current process cannot safely be interrupted, report runtime launch not tested. Do not start a second conflicting bridge/Handy or claim standalone from an archive listing alone.

## 8. Exact command / execution instructions

From Windows PowerShell, after downloading the slice into Downloads, run the following to place the work order into the actual Murmur repo; this copies documentation only:

```powershell
$repo = 'C:\000_OpenClawOwnedWorkspace\repos\Murmur'
Set-Location -LiteralPath $repo
New-Item -ItemType Directory -Path '.\docs\slices' -Force | Out-Null
Copy-Item -LiteralPath "$HOME\Downloads\Murmur_Slice_100_GABVS_Portable_Recovery.md" -Destination '.\docs\slices\slice_100_work_order.md'
```

Use the existing Codex session in the Factory WSL distribution. If opening a terminal is necessary, `wsl -d eMachination_Factory`, then `cd /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur`. In Codex, submit the following instruction:

> Execute docs/slices/slice_100_work_order.md against the live Murmur and Handy roots. Preserve both source trees before altering anything. Use the existing installed GABVS Lite native consumer adoption, backup and portable commands, as confirmed by installed help. Embed the actual operational GABVS in the portable development package. Include the existing Slice 099 compiled release only if present; do not install more application code or dependencies. Run one independent recovery check and record actual commands, output archive paths and test results in docs/slices/slice_100_summary.md. No further feature slices, global updates, startup changes, hash gates, backup deletion or new backup infrastructure. Stop after the packaging/recovery report, or report the precise blocker. Do not delegate to other models or switch models.

The actual GABVS adoption and portable command lines must be resolved and executed by Codex from the installed release, not guessed here. Have Codex record them in the summary for repeat use.

## 9. Action type and completion

Source checkpoint → native consumer adoption → portable package → independent recovery test → summary. In docs/slices/slice_100_summary.md record actual pre-change archive and portable archive paths/sizes, native GABVS release/profile, member source roots, executable included or absent, model and runtime prerequisites, exact native commands to generate the next portable, test results, activity archive location, limitations and any changed files. If blocked, preserve the completed source checkpoint and identify the unresolved native operation. Stop here until owner reviews. No Slice 101 or additional software installation.

Authoring environment: inspected reconstructed Murmur and Handy sources and Slice 099 deployment script, plus GABVS Lite design, historical consumer adoption guide and backup-retention document. The live Windows/WSL installation was not accessible. No live backup, native adoption, Windows release build or recovery test was performed in this environment. This is a scoped execution packet for local Codex.
