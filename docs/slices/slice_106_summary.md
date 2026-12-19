# Slice 106 — Portable Windows release

Adds a PyInstaller one-folder Murmur bridge build that reuses the staged Slice 099 Handy release. The quick installer copies the release to a chosen directory; the explicit launcher checks for existing Handy and verifies the `murmur-direct` model at the configured local port before launching Handy. It refuses an unrelated listener and never kills a running Handy process or configures login startup.

In frozen mode, bundled references and skills resolve from PyInstaller resources. Personal vocabulary uses `%LOCALAPPDATA%\Murmur\user_vocabulary.md`, outside the installed folder, and exclusive initialization preserves existing content. Development mode retains the repository vocabulary location. Existing vocabulary operations and APIs are unchanged.

Packaging command used: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\deployment\Build_Murmur_106.ps1 -OutputDirectory .\deployment\Murmur_Portable_106_20261217`. Install with `Install_Murmur_106.ps1 -InstallDirectory <chosen path>` and launch with `Launch_Murmur_106.ps1`. See `deployment/slice_106_portable_release.md` for full commands, data location, limitations, and removal.

The portable package does not qualify native Codex CLI delivery: it requires explicit session/CLI configuration and actual receipt verification. MCP additionally requires the optional SDK and compatible host. Owner-controlled daily-use desktop acceptance is not implied by build or HTTP tests.
