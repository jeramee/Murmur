# Slice 112 — Release consolidation and GitHub preparation

**Outcome: BLOCKED for public release clearance.** An internal Windows release candidate was built and smoke-tested. The public package cannot be cleared while the candidate includes Handy branding assets under upstream redistribution guidance that reserves those assets. No owner brand/permission decision is recorded in this repository.

## Scope and files

Inspected the live README and runtime README; bridge, control integration, XQC and vocabulary implementation; Slices 109–111 reports; Slice 106 build, install, and launch scripts; staged Handy release and license; existing portable outputs; `test_slice106.py`, `test_handy_bridge.py`, and adjacent bridge/vocabulary/delivery tests; and the existing root license. The previous Slice 101–111 work and running installation were preserved.

Changed or added:

- `README.md`, `runtime/README.md` — product-facing overview and separation of the desktop product from the DSL runtime.
- `deployment/Build_Murmur_106.ps1` — includes the existing product docs, root license, contributor guide, and third-party notices in builds.
- `deployment/slice_106_portable_release.md` — labels this as historic instructions and points to current docs.
- `docs/quick-start.md`, `docs/architecture.md`, `docs/configuration.md`, `docs/troubleshooting.md`, `docs/release-notes.md`, `CONTRIBUTING.md`, `THIRD_PARTY_NOTICES.md` — user, contributor, architecture, configuration, and attribution material.
- `docs/slices/slice_112_summary.md` — this report.

No application runtime code, routes, configuration semantics, Handy installation, or Git history changed. No screenshots were present in the repository; none were fabricated or captured from the running desktop.

## Candidate and build

The repository's existing PyInstaller/PowerShell entry point built `deployment/Murmur_XQC_RC_20261218`. It contains the one-folder bridge executable, staged Handy binary/resources, launcher, installer, Murmur license, product documentation, XQC reference, and third-party notices. A portable ZIP is available in `artifacts/releases/Murmur_XQC_RC_20261218.zip`.

Exact build command:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Build_Murmur_106.ps1 -OutputDirectory .\deployment\Murmur_XQC_RC_20261218
```

Result: exit code 0 (Python 3.13.0; PyInstaller 6.22.3). Full captured output is in `artifacts/slice112_evidence/build-candidate.txt`.

## Tests and smoke checks

- Targeted existing deployment test: `python -m unittest discover -s tests -p test_slice106.py -v` — **5 passed**, exit 0.
- Related bridge regression: `python -m unittest discover -s tests -p test_handy_bridge.py -v` — **8 passed**, exit 0.
- Portable bridge smoke: bundled `MurmurBridge.exe --help` exited 0; bridge started on `127.0.0.1:17335`, returned seven routes including `murmur-direct`, and the test-created process exited after the probe. No Handy instance was launched.
- Installer smoke: the existing PowerShell installer copied the release into a unique `%TEMP%` test folder; the bridge, Handy, launcher, license, notices, and user guide were present. Exit 0. The two owner Handy PIDs were unchanged.
- Uninstall: **BLOCKED / NOT VERIFIED.** The test install is in the verified unique Temp directory recorded in `artifacts/slice112_evidence/installer-smoke.txt`. Removal of that directory was rejected by the environment's command policy. No alternate deletion mechanism was used. The retained test folder is isolated from the installed application and user profile.

Captured command records and actual output are under `artifacts/slice112_evidence/`.

## Verified and unverified

Verified: unit-level launcher/installer behavior; bridge route discovery in the built binary; bridge start/HTTP response/controlled test-process shutdown; installer copy to a separate directory; owner Handy PIDs remained unchanged.

Unverified: starting the packaged Handy UI, microphone capture, overlay, global shortcut, transcription-model acquisition, focused-app text insertion from this candidate, complete application shutdown, and live Codex session receipt/execution. The existing owner Handy and bridge processes were left alone. The transcription model is not bundled; Handy may download it on first use. Settings and personal vocabulary are per-user AppData, so the folder distribution does not carry a user profile.

## Public distribution blocker and owner decision

The staged Handy 0.10.3 binary retains Handy name/logo/icon assets. The upstream Handy project describes those brand assets as not open-source and restricts unofficial redistributions from using them or implying endorsement. The included upstream code license does not itself grant rights to those marks/assets. Before publishing, the owner must choose an approved path: obtain applicable written permission, or approve a compliant package rebranding/removal plan and resulting product identity. Until then, the candidate ZIP is for internal review only and is **not cleared for public GitHub or Windows redistribution**.

The root Murmur `LICENSE` (WTFPL v2) was already present and was preserved. Third-party notices identify the other bundled components and link to their upstream notices. Final legal review of exact binary provenance remains required before redistribution.

## Next owner-operated acceptance

After resolving the Handy branding/redistribution decision and on a machine where the owner can safely use an isolated installation: install the candidate into a new chosen directory, launch via `Launch_Murmur_106.ps1`, configure/download a Handy speech model, dictate `Swarm the city map.` into a plain text editor using the owner's chosen route, confirm transcription and XQC output/insertion, then close Handy and the bridge and remove that test installation. Test the optional Codex route separately; inspect the exact target session because CLI queue acceptance does not establish execution. Preserve the existing production installation until that acceptance is complete.
