# Third-party notices and redistribution review

This file distinguishes **public source-repository publication** from **Windows binary redistribution** and records the third-party components and upstream references relevant to Murmur. Retain upstream license and attribution notices when redistributing code or binaries.

## Source publication vs. binary redistribution

- **Public GitHub source repository:** Contains Murmur-authored Python, JavaScript, Markdown, and PowerShell source files, tests, and documentation under the root [WTFPL v2](LICENSE). It intentionally **excludes** `deployment/Handy_Murmur_099/`, `handy.exe`, GGML/whisper/Silero binaries, and Handy brand assets.
- **Windows portable/installer binary release (separate, blocked):** Bundles a staged Handy 0.10.3 executable and brand assets. Binary redistribution remains blocked until Handy's upstream branding restrictions are resolved.

## Handy

The excluded local staging directory `deployment/Handy_Murmur_099` contains Handy 0.10.3 and its upstream `LICENSE` (MIT, Copyright 2025 CJ Pais). Handy's source code is not included in this repository. Handy's upstream project states that its **name, logo, icon, and brand assets are not open-source** and that unofficial distributions must use their own branding and must not imply Handy endorsement. **Public binary redistribution is blocked pending upstream permission or an owner-approved compliant rebranding/package plan.** Do not publish bundled Handy binaries as-is.

References: [Handy project](https://github.com/cjpais/Handy), [Handy releases](https://github.com/cjpais/Handy/releases), [upstream license](https://github.com/cjpais/Handy/blob/main/LICENSE).

## Upstream references and influences

- **xqcstack ([lucifertrj/xqcstack](https://github.com/lucifertrj/xqcstack)):** Acknowledged in `README.md` as an inspiration/reference for XQC-related development. No `xqcstack` source files or binaries are vendored in this repository.
- **murmur ([mouadja02/murmur](https://github.com/mouadja02/murmur)):** Acknowledged in `README.md` as a separate, independently named project noted in Murmur's development history. No files from that project are vendored in this repository.

If any future contribution incorporates third-party source code directly, record its exact file provenance and upstream license here before publishing.

## Speech and native runtime components

The excluded Handy binary package includes GGML/whisper.cpp-related native libraries, `transcribe.dll`, and a Silero VAD model conversion. Upstream projects identify their code under MIT; preserve the packaged Handy license and review source-specific attribution for the exact binary build before any binary publication: [transcribe.cpp license](https://github.com/handy-computer/transcribe.cpp/blob/main/LICENSE), [whisper.cpp license](https://github.com/ggml-org/whisper.cpp/blob/master/LICENSE), [Silero VAD](https://github.com/snakers4/silero-vad). The transcription speech model itself is not bundled.

## Optional Python dependencies (not vendored)

- **PyYAML:** Required at runtime only for the Murmur DSL (`runtime/murmur.py`); installed separately by the user.
- **mcp:** Optional Python SDK required only for `runtime/murmur_mcp.py`; installed separately by the user.
- **PyInstaller:** Build-time dependency for Windows packaging only. Its license includes the GPL v2 exception for generated executables and Apache 2.0 terms for specific files; see the [PyInstaller license notice](https://pyinstaller.org/en/stable/license.html). Preserve the license file shipped with the installed PyInstaller package when preparing a public binary distribution.

## Murmur

Murmur-authored repository material carries the existing root [WTFPL v2](LICENSE). That license selection is preserved; it does not cover third-party materials, dependencies, or marks.
