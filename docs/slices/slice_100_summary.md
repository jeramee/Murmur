# Slice 100 — GABVS Lite adoption and portable recovery

**Status: BLOCKED after source preservation and independent source recovery test.** The pre-change backup is usable, but native consumer adoption and the native portable package could not proceed: the installed GABVS Lite release has no compatible operational-runtime ZIP. Its documented `add` operation rejected the installed source tree, and this work did not bypass that requirement or construct a substitute runtime.

## Roots and installed release

- Murmur: `C:\000_OpenClawOwnedWorkspace\repos\Murmur`
- Patched Handy: `C:\000_OpenClawOwnedWorkspace\repos\Handy_Murmur_098\Handy-main`
- GABVS Lite: `/home/jeramee/eMachination_Software_Factory/GABVS_Lite` in WSL distro `eMachination_Factory`
- Native launcher: `/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS` (WSL shell launcher to `srs/gabvs_lite.py`)
- Installed GABVS version: 1.2.2, native WSL; Python 3.12.3 available. No `srs/runtime` directory exists.
- The factory has `New_Build/GABVS_Lite_WSL_Source_20261212_202704_2177.zip` (83,645 bytes), a **source** portable, not an operational-runtime package. No compatible runtime package was present in GABVS `New_Build/` or `artifacts/`.
- Expected Slice 099 executable exists: `deployment/Handy_Murmur_099/handy.exe`, 32,882,688 bytes. It and staged DLLs were not repackaged because native GABVS adoption failed.
- The referenced `/home/jeramee/.openclaw/workspace/AGENTS.md`, `README_SYNC_POLICY.md`, and `REPO_CREATION_CHECKLIST.md` were absent in the WSL installation.

## Source checkpoint

- Archive: `D:\eMachination_Backups\Murmur\Slice100_PreChange_Murmur_Handy_20261217_022340.zip`
- Size: 35,706,637 bytes; 597 ZIP entries. It contains distinct `Murmur/` and `Handy-main/` trees. Git data, generated build/cache directories, local databases, audio, downloaded model weights, credentials/settings, and generated output/backups were excluded. The private Murmur vocabulary file was retained in this private recovery archive.
- An independent extraction was made under `D:\eMachination_Backups\Murmur\Slice100_Restore_Test_20261217\`.

## Native operations and blocker

Installed help was read for `add`, `backup`, `portable`, and `runtime`. The native syntax supported by this release is `add --target ... --source ...`, `backup`, and `portable --runtime {all,none,gabvs,application}`. `add --source` selects a GABVS operational-runtime ZIP, not an arbitrary source checkout.

Commands and observed results:

```text
/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS --project-root /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur inspect
=> config_status=missing_or_unconfigured; project root resolved to live Murmur.

/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS --project-root /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur backup
=> rejected: Explicit project operation requires a valid local gabvs.json; no legacy fallback is allowed.

/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS add --target /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur --source /home/jeramee/eMachination_Software_Factory/GABVS_Lite --name Murmur
=> exit 1: add failed: No compatible GABVS operational runtime package found in: /home/jeramee/eMachination_Software_Factory/GABVS_Lite
```

The failed `add` made no adoption changes. No GABVS project config or launcher, native GABVS backup, portable package, or successor package was produced. Native portable packaging cannot be run against Murmur without adoption/configuration. No consumer-owned files or product code were changed.

## Independent source recovery test

Commands were run from the extracted Murmur root:

```bash
python3 runtime/handy_bridge.py --help
python3 -m unittest discover -s tests -p test_direct.py
```

Results: bridge help exited successfully; direct translation tests **8 passed** in 0.179 seconds (`OK`). Native GABVS inspect was then run as:

```bash
/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS --project-root /mnt/d/eMachination_Backups/Murmur/Slice100_Restore_Test_20261217/Murmur inspect
```

It reported that exact extracted Murmur path as `project_root` and `config_status=missing_or_unconfigured`; this confirms target selection, not standalone GABVS readiness. Restored membership checks passed for the Murmur bridge, reference, skill, Handy Rust overlay, frontend overlay, `src-tauri/Cargo.toml`, `src-tauri/Cargo.lock`, `package.json`, `bun.lock`, and Handy `AGENTS.md`.

The 099 GUI was not launched. No independent portable archive existed to test, so the requested portable-extraction, packaged GABVS help/inspection, successor package, and runtime GUI tests remain blocked/not run. The 099 EXE was verified present on disk but DLL/resource co-packaging and application launch were not tested.

## Repeat instructions / prerequisites

After an approved GABVS operational-runtime package is made available locally, rerun native adoption from WSL using the installed help syntax:

```bash
/home/jeramee/eMachination_Software_Factory/GABVS_Lite/GABVS add \
  --target /mnt/c/000_OpenClawOwnedWorkspace/repos/Murmur \
  --source /absolute/path/to/compatible/GABVS_operational_runtime_source \
  --name Murmur
```

Then configure native source membership to include both roots (using supported project configuration and the work-order combined-root layout), and invoke the documented portable form `GABVS --project-root <adopted-root> portable --runtime all` after declaring actual 099 runtime paths. Use the native verifier and verify/extract the resulting package. These commands are prerequisites only; they were not claimed as executed. Do not assume the Linux GABVS launcher is a Windows-native executable. Extracted WSL GABVS use requires Python 3.10+; Windows 099 launch/build prerequisites were not re-tested. Rebuilding Handy needs the existing Rust/Bun/toolchain/model prerequisites described by its project docs. The nonsecret local settings recipe recorded by the work order is endpoint `http://127.0.0.1:7335/v1`, model `murmur-direct`, prompt literal `${output}`, post-processing enabled, raw `Ctrl+Space`, and Murmur `Ctrl+Shift+Space`, with review-only/no automatic submit. Live settings were not changed or inspected for credentials. No private settings or vocabulary were included in a shareable portable because no portable was produced.

## Activity and changed files

- GABVS native request/session capture could not be attached to Murmur because native adoption failed before a local project configuration existed. Activity archive: `artifacts/Slice100_Activity_20261217.zip`. Review ZIP: `artifacts/Slice100_Review_BLOCKED_20261217_v3.zip` (final evidence set).
- Changed repository files: this summary and Slice 100 activity/review artifacts only. No product source, Handy source, live settings, startup registration, or central GABVS files were modified.
- Stop point: Slice 100 only; no later feature work started.
