# Slice 099 — Local standalone deployment

## Checkpoint
Owner reported Slice 098 native pink/green overlay and direct browser insertion working; initial intermittent raw-mode interruption appears to have cleared. The Windows test record includes three frontend tests, one Rust routing test and a successful Vulkan-enabled development build. Owner confirmed real Murmur translation and HTTP response. No root cause was established for the temporary interruption.

## Implementation
A deployment PowerShell script operates against the existing owner-side source. Build uses Tauri's native release build with embedded frontend and no installer/bundle. It copies the release executable, native transcription DLLs staged by Handy's build.rs, and the existing resources including tray icons and VAD into a stable directory, preserving the MIT license. It does not replace installed stock Handy, edit source, migrate data, disable security features or stop any running application.

Default location: C:\000_OpenClawOwnedWorkspace\repos\Murmur\deployment\Handy_Murmur_099

## Apply (PowerShell)
Download the ZIP and run:

    Set-Location -LiteralPath 'C:\000_OpenClawOwnedWorkspace\repos\Murmur'
    Expand-Archive -LiteralPath "$HOME\Downloads\Murmur_Slice099_Standalone_Deployment.zip" -DestinationPath (Get-Location).Path -Force
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Deploy_Murmur_099.ps1

The release build may take a while and consume substantial disk space. Existing development build remains available while it compiles. Build errors stop before new deployment files are copied. The tested machine already has Bun, Cargo, MSVC, CMake and Vulkan SDK. The script restores the Cargo and Vulkan PATH for its process. It expects the same default native target layout used in this session and accepts alternate HandySource and MurmurRepo paths. It is not a Windows installer and no signed upstream installer is produced.

## Launch and test
Quit the running development Handy and any old Handy instances through their tray menus (or Ctrl+C in the development terminal). Leave the existing Murmur bridge running if available. Then run from the Murmur repo:

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Deploy_Murmur_099.ps1 -Action Launch

Launch checks for conflicting Handy instances, starts the existing bridge minimized if absent, confirms its model endpoint, then starts the staged GUI executable. No development web server should be needed. Use the same configured Ctrl+Space / Ctrl+Shift+Space bindings in a text editor and browser. Alternate raw and processed takes; wait for each to finish. Native app shares Handy's existing identity and settings; don't run both versions together. Keep the original executable for recovery, do not reinstall it.

Expected raw: Swarm the city.
Expected green route: Parallelize independent work on the city where useful; coordinate results.
Green denotes selected processing route, not guaranteed success. If native failure notification appears, inspect bridge and Handy status. Evaluate warm/cold behavior in the optimized release before making any further latency changes.

## Startup after live test
With the working release running:

    powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Deploy_Murmur_099.ps1 -Action BridgeStartup

This creates or replaces only the named current-user Murmur Bridge.lnk shortcut targeting the existing Python executable (minimized) and repo working directory. In the staged Handy app, enable its native launch-at-login setting and optionally start-hidden. Do not add a second Handy startup shortcut; verify the native registration points to the staged executable, not the original or development build. A reboot is not required to test launch behavior. Check existing startup items before claiming login deployment qualified. Since stock and custom builds share settings, avoid applying upstream automatic updates over the custom build; choose how to handle upstream updates separately. The script does not change updater preferences.

## Verification
Inspected the actual supplied Handy 0.10.3 source, Tauri bundling config, build.rs DLL staging and native autostart implementation. No code changes to the successful overlay or translator. Windows PowerShell, the Windows Rust toolchain and desktop are unavailable in the delivery environment; the script's execution, production build and startup registration are not yet verified. No local owner files or startup settings were changed. Owner-side release compilation and operational testing remain the next checkpoint.
