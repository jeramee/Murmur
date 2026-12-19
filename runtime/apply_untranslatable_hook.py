#!/usr/bin/env python3
"""Idempotently wire `runtime/untranslatable.py` into existing Murmur runtime files.

Designed to be safe across Murmur v0.8.2 through v0.9.2+ without clobbering
existing Voice Desk, Direct Dictation, or Codex CLI code.
"""

from __future__ import annotations

import py_compile
import shutil
import sys
from pathlib import Path

MARKER_START = "# >>> MURMUR_UNTRANSLATABLE_V093_HOOK >>>"
MARKER_END = "# <<< MURMUR_UNTRANSLATABLE_V093_HOOK <<<"

XQC_HOOK_BLOCK = f"""
{MARKER_START}
try:
    from untranslatable import maybe_wrap_untranslatable as _murmur_maybe_wrap_untranslatable
except Exception:
    try:
        from runtime.untranslatable import maybe_wrap_untranslatable as _murmur_maybe_wrap_untranslatable
    except Exception:
        _murmur_maybe_wrap_untranslatable = None


def apply_untranslatable_fallback(original_text: str, resolved_text: str | None = None, *, context_note: str | None = None) -> str:
    if _murmur_maybe_wrap_untranslatable is None:
        return (resolved_text or original_text or "").strip()
    return _murmur_maybe_wrap_untranslatable(
        original_text,
        resolved_text,
        context_note=context_note,
    )
{MARKER_END}
"""


def patch_file_idempotent(target: Path, hook_block: str) -> str:
    if not target.exists():
        return f"skipped (missing: {target})"
    content = target.read_text(encoding="utf-8-sig")
    if MARKER_START in content and MARKER_END in content:
        before = content.split(MARKER_START, 1)[0].rstrip()
        after = content.split(MARKER_END, 1)[1]
        updated = before + "\n\n" + hook_block.strip() + "\n" + after.lstrip("\n")
        action = "updated"
    else:
        updated = content.rstrip() + "\n\n" + hook_block.strip() + "\n"
        action = "attached"

    backup = target.with_suffix(target.suffix + ".v093.bak")
    shutil.copy2(target, backup)
    try:
        target.write_text(updated, encoding="utf-8", newline="\n")
        py_compile.compile(str(target), doraise=True)
        backup.unlink(missing_ok=True)
    except Exception:
        shutil.copy2(backup, target)
        backup.unlink(missing_ok=True)
        raise
    return f"{action} ({target.name})"


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    xqc_path = repo_root / "runtime" / "xqc.py"
    bridge_path = repo_root / "runtime" / "handy_bridge.py"
    print("xqc.py:", patch_file_idempotent(xqc_path, XQC_HOOK_BLOCK))
    print("handy_bridge.py:", patch_file_idempotent(bridge_path, XQC_HOOK_BLOCK))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
