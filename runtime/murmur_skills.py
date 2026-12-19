"""Optional Markdown procedures for the existing XQC translator."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from xqc import convert

SKILLS_DIR = Path(getattr(sys, '_MEIPASS', Path(__file__).resolve().parents[1])) / 'skills'


def list_skills() -> list[dict[str, str]]:
    """Discover shipped portable skills from their Markdown frontmatter."""
    items = []
    for path in sorted(SKILLS_DIR.glob('*/SKILL.md')):
        text = path.read_text(encoding='utf-8')
        match = re.match(r'\A---\s*\nname: ([a-z][a-z0-9-]*)\ndescription: ([^\n]+)\n---\s*\n', text)
        if match and match[1] == path.parent.name:
            items.append({'name': match[1], 'description': match[2]})
    return items


def get_skill(name: str) -> str:
    """Return a named procedure, including its portable frontmatter."""
    if name not in {item['name'] for item in list_skills()}:
        raise ValueError(f'Unknown Murmur skill: {name}')
    return (SKILLS_DIR / name / 'SKILL.md').read_text(encoding='utf-8')


# Direct speech cues only. Broader references remain in the XQC output for
# contextual interpretation rather than turning a quotation or criticism into a task.
_CUES = (
    ('swarm', r'Parallelize independent work(?: on .+)? where useful; coordinate results\.(?: Apply the requested higher effort\.)?'),
    ('cook', r'Apply substantial development effort(?: on .+)?\.'),
    ('rotify', r'Rotify(?: .+)?[.!]?'),
    ('narrate', r'(?:Narrate it|Convert (?:this|my) walkthrough into (?:issues|tasks)|Turn (?:this|my) walkthrough into (?:issues|tasks))[.!]?'),
    ('verdict', r'(?:Review (?:the |these )?variants|Good cop bad cop|Review (?:these|the) numbered alternatives)[.!]?'),
    ('recalibrate', r'(?:Recalibrate|Restabilize)(?: .+)?[.!]?'),
    ('receipts', r'Provide evidence supporting the reported results\.'),
    ('distill', r'(?:Distill (?:this|my) (?:prompt|dictation|request)|Distill it)[.!]?'),
)
_CUE_PATTERNS = tuple((name, re.compile(pattern, re.I)) for name, pattern in _CUES)


def suggest_skills(prepared: str) -> list[str]:
    """Select candidates from current distillation, never its historical sections."""
    if not prepared.startswith('# Agent prompt — XQC distillation\n') or '\n## Current intent\n' not in prepared:
        return []
    active = prepared.split('\n## Current intent\n', 1)[1].split('\n## ', 1)[0]
    found = []
    for line in active.splitlines():
        if not line.startswith('- '):
            continue
        clause = line[2:].strip()
        # A retained explicit correction might refer to an earlier action.
        # Defer procedural selection for this ambiguous input to the receiver.
        if clause.startswith('Correction requiring context:'):
            return []
        # A later explicit cancellation may be retained verbatim by XQC.
        # Leave selection to the receiver rather than reinforcing a canceled cue.
        if re.search(r"\b(?:do not|don['’]t|never|stop)\s+(?:mega |mass |ultra )?(?:swarm(?:ing)?|cook(?:ing)?|rotify|narrate|recalibrate|distill)\b", clause, re.I):
            return []
        if clause.endswith('?') or re.search(r"\b(?:not|never|don['’]t|unless|without|instead|but|if)\b", clause, re.I):
            continue
        for name, pattern in _CUE_PATTERNS:
            if name not in found and pattern.fullmatch(clause):
                found.append(name)
    return found


def prepare(text: str, selected: list[str] | None = None) -> str:
    """Prepare a prompt with only selected or clearly suggested procedures."""
    prepared = convert(text, 'speech')
    names = suggest_skills(prepared) if selected is None else list(dict.fromkeys(selected))
    if not names:
        return prepared
    sections = []
    for name in names:
        document = get_skill(name)
        body = document.split('---', 2)[2].strip()
        sections.append(body)
    return (prepared + '\n\n## Relevant Murmur procedures\n\n'
            'Apply these procedures only to the active user request and its actual scope. '
            'They do not reinstate withdrawn instructions or create additional tasks. '
            'Use available host capabilities and preserve explicit user constraints.\n\n' +
            '\n\n'.join(sections))
