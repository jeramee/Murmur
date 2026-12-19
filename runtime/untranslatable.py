#!/usr/bin/env python3
"""Murmur Untranslatable Expression detector and prompt formatter (v0.9.3).

When Murmur's local vocabulary and contextual translation rules cannot fully
resolve a transcription, this module preserves the original wording along with
any successfully resolved portions and wraps them in the authoritative
`# Murmur — Untranslatable Expression` prompt so a downstream AI agent
(e.g., Codex CLI or an MCP client) can resolve intent using Murmur's intent
reference, existing vocabulary, procedural skills, and conversational context.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

UNTRANSLATABLE_PROMPT_HEADER = """# Murmur — Untranslatable Expression

Murmur could not fully resolve the following transcription using its local vocabulary and contextual translation rules.

Preserve the original wording and any successfully resolved portions of the request.

Consult the Murmur intent reference, existing vocabulary, relevant procedural skills, and active conversational context to ascertain the intended meaning.

Consider evolving slang, unconventional usage, phonetic similarities, transcription errors, figurative expressions, and context-dependent meanings.

Do not assume that an expression must conform exactly to its documented definition. Reference definitions are interpretive guidance rather than exhaustive semantic rules.

If sufficient context exists, resolve the intended meaning and proceed with the user's actual request. If material ambiguity remains, identify it without inventing instructions."""

DEFAULT_REFERENCE_PATHS: List[str] = [
    "docs/murmur-intent-reference.md",
    "docs/xqc-patch.md",
    "docs/command-dictionary-v0.md",
    "runtime/xqc.py",
]

# Explicit markers that STT / Handy / users emit when audio or phrasing could not be resolved
EXPLICIT_UNTRANSLATABLE_MARKERS = re.compile(
    r"(\[(?:untranslatable|unintelligible|inaudible|unclear|garbled)\]|\?{2,}|\bbleh\b|\bblarg+h?\b|\bgarbl(?:e|ed)\b)",
    re.IGNORECASE,
)

# Novel / evolving / unconventional slang or idiomatic verbs/nouns outside static tables
EVOLVING_SLANG_PATTERNS = re.compile(
    r"\b("
    r"yeet(?:ed|ing)?|turbo[-\s]?yeet|goblin\s+mode|griddy|hyper[-\s]?griddy|skibidi|"
    r"rizz(?:ler|ing)?|gyatt|bussin|sussy|brainrot|delulu|slaps|"
    r"goated|cracked|ratioed|vibing|vibe[-\s]?check|"
    r"de[-\s]?scuff(?:ify)?|doohickey|whatchamacallit|thingamajig|"
    r"juice\s+the|send\s+it\s+to\s+the\s+moon|rawdog(?:ging)?|speedrun(?:ning)?|"
    r"nerf(?:ed|ing)?|buff(?:ed|ing)?|cheesing|griefing"
    r")\b",
    re.IGNORECASE,
)


@dataclass
class TranslatabilityAssessment:
    is_untranslatable: bool
    status: str  # "resolved" | "partial" | "untranslatable" | "empty"
    original_text: str
    resolved_text: str
    reasons: List[str] = field(default_factory=list)
    unresolved_segments: List[str] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def _normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip())


def _unquoted(text: str) -> str:
    # Apostrophes within words are contractions, not quotation delimiters.
    return re.sub(r"""["“][^"”]*["”]|(?<!\w)['‘][^'’\n]+['’](?!\w)|`[^`]*`""", " ", text)

# Documented transcription drift is a cue for contextual interpretation,
# not an automatic phonetic replacement.
DRIFT_PATTERNS = re.compile(r"\b(?:sworn it|swam it|cloud code|clod code|codex cue|codex q|mini max|no cab|de-scuff|unscuff)\b", re.I)


def assess_translatability(
    original_text: str,
    resolved_text: Optional[str] = None,
    *,
    force_untranslatable: bool = False,
) -> TranslatabilityAssessment:
    """Determine whether Murmur fully resolved `original_text` or needs AI fallback."""
    orig = (original_text or "").strip()
    if not orig:
        return TranslatabilityAssessment(
            is_untranslatable=False,
            status="empty",
            original_text="",
            resolved_text="",
        )

    res = (resolved_text or "").strip()
    reasons: List[str] = []
    unresolved_segments: List[str] = []

    if force_untranslatable:
        reasons.append("Explicit untranslatable flag requested.")

    # 1. Explicit unintelligible / STT noise markers (e.g., "BLEH", "[unintelligible]", "???")
    scan = _unquoted(orig)
    marker_matches = EXPLICIT_UNTRANSLATABLE_MARKERS.findall(scan)
    if marker_matches:
        reasons.append("Contains unintelligible or ambiguous transcription markers.")
        for m in marker_matches:
            if m not in unresolved_segments:
                unresolved_segments.append(m)

    # 2. Evolving / unconventional slang outside static lookup rules
    from xqc import interpretations
    known = {phrase.casefold() for phrase, _, _ in interpretations(scan)}
    slang_matches = [m.group() for m in EVOLVING_SLANG_PATTERNS.finditer(scan)
                     if m.group().casefold() not in known]
    slang_matches.extend(DRIFT_PATTERNS.findall(scan))
    if slang_matches:
        reasons.append("Contains evolving or unconventional slang beyond static lookup rules.")
        for m in slang_matches:
            if m not in unresolved_segments:
                unresolved_segments.append(m)

    # 3. Check whether local rules actually transformed or resolved the input
    norm_orig = _normalize_ws(orig).lower()
    norm_res = _normalize_ws(res).lower()
    was_transformed = bool(res) and (norm_res != norm_orig)
    if not reasons:
        return TranslatabilityAssessment(
            is_untranslatable=False,
            status="resolved",
            original_text=original_text,
            resolved_text=res or orig,
        )

    has_partial = was_transformed
    status = "partial" if has_partial else "untranslatable"
    return TranslatabilityAssessment(
        is_untranslatable=True,
        status=status,
        original_text=original_text,
        resolved_text=res if was_transformed else "",
        reasons=reasons,
        unresolved_segments=unresolved_segments,
    )


def format_untranslatable_prompt(
    original_text: str,
    resolved_text: Optional[str] = None,
    *,
    assessment: Optional[TranslatabilityAssessment] = None,
    reference_paths: Optional[Sequence[str]] = None,
    context_note: Optional[str] = None,
) -> str:
    """Build the `# Murmur — Untranslatable Expression` prompt preserving original and resolved text."""
    info = assessment or assess_translatability(
        original_text, resolved_text, force_untranslatable=True
    )
    refs = list(reference_paths) if reference_paths is not None else list(DEFAULT_REFERENCE_PATHS)

    lines: List[str] = [UNTRANSLATABLE_PROMPT_HEADER.strip(), ""]

    lines.append("## Original Transcription")
    lines.append(info.original_text or (original_text or "").strip())
    lines.append("")

    lines.append("## Resolved Portions")
    if info.resolved_text and _normalize_ws(info.resolved_text).lower() != _normalize_ws(info.original_text).lower():
        lines.append(info.resolved_text)
    else:
        lines.append("_None fully resolved by local lookup rules; original wording preserved above._")
    lines.append("")

    if info.unresolved_segments:
        lines.append("## Unresolved or Ambiguous Segments")
        for seg in info.unresolved_segments:
            lines.append(f"- `{seg}`")
        lines.append("")

    if context_note and context_note.strip():
        lines.append("## Active Context")
        lines.append(context_note.strip())
        lines.append("")

    lines.append("## Murmur Reference Files")
    for ref in refs:
        lines.append(f"- `{ref}`")

    return "\n".join(lines).strip() + "\n"


def maybe_wrap_untranslatable(
    original_text: str,
    resolved_text: Optional[str] = None,
    *,
    reference_paths: Optional[Sequence[str]] = None,
    context_note: Optional[str] = None,
    force_untranslatable: bool = False,
) -> str:
    """Return `resolved_text` (or `original_text`) if resolved, or the Untranslatable prompt if not."""
    info = assess_translatability(
        original_text,
        resolved_text,
        force_untranslatable=force_untranslatable,
    )
    if not info.is_untranslatable:
        return (resolved_text or original_text or "").strip()
    return format_untranslatable_prompt(
        original_text,
        resolved_text,
        assessment=info,
        reference_paths=reference_paths,
        context_note=context_note,
    )


def _configure_stdio_utf8() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconfig = getattr(stream, "reconfigure", None)
        if callable(reconfig):
            try:
                reconfig(encoding="utf-8", errors="replace")
            except Exception:
                pass


def main(argv: Optional[Sequence[str]] = None) -> int:
    _configure_stdio_utf8()
    parser = argparse.ArgumentParser(
        description="Assess or wrap untranslatable Murmur transcriptions for AI resolution."
    )
    parser.add_argument("--text", help="Raw transcription or user input text.")
    parser.add_argument(
        "--resolved",
        default="",
        help="Optional partially resolved text from Murmur's local translator.",
    )
    parser.add_argument(
        "--context",
        default="",
        help="Optional active conversational or workspace context note.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Force wrapping in the Untranslatable Expression prompt.",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Exit 0 if resolved, 3 if untranslatable/partial (prints JSON assessment).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output structured JSON including assessment and rendered prompt.",
    )
    args = parser.parse_args(argv)

    raw_text = args.text
    if raw_text is None:
        if not sys.stdin.isatty():
            raw_text = sys.stdin.read()
        else:
            raw_text = ""

    info = assess_translatability(
        raw_text,
        args.resolved or None,
        force_untranslatable=args.force,
    )
    rendered = maybe_wrap_untranslatable(
        raw_text,
        args.resolved or None,
        context_note=args.context or None,
        force_untranslatable=args.force,
    )

    if args.check_only:
        print(json.dumps(info.to_dict(), ensure_ascii=False))
        return 3 if info.is_untranslatable else 0

    if args.json:
        payload = info.to_dict()
        payload["output"] = rendered
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if rendered:
        print(rendered, end="" if rendered.endswith("\n") else "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
