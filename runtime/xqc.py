#!/usr/bin/env python3
"""XQC Patch: convert informal intent or Murmur documents into agent prompts."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

# Ordered aliases are contextual interpretations, not executable primitives.
# The longest phrase wins at the same position (e.g. mega cook before cook).
VOCABULARY = {
    "reduce swarm": (("swarm a little bit less", "swarm less", "don't cook too hard", "do not swarm everything"), "Reduce unnecessary parallel work and coordination overhead; continue the underlying task."),
    "end swarm": (("end swarm", "stop swarming"), "Stop adding parallel workers and coordinate completion or handoff of current work as requested."),
    "swarm": (("zerg it", "mass distributed", "mega swarm", "mass swarm", "keep swarming", "swarm it", "swarming", "swarm", "macro-tasking", "macro tasking", "mass swarming"), "Split independent tasks among available agents in parallel where useful; integrate results. Do not assume a particular agent count."),
    "mega cook": (("mega cooking", "mega cook", "ultra cook", "cook mode"), "Make a substantial, high-effort attempt at the stated task; prioritize the requested quality and scope."),
    "let cook": (("let him cook", "let her cook", "let them cook", "let claude cook", "let codex cook", "let it cook"), "Allow the current work to continue without unnecessary interruption."),
    "overcook": (("i overcooked", "overcooked", "overcook", "overcooking", "over cooking"), "Failure or excessive scope/complexity; identify the failed approach and simplify, repair or retract it as directed."),
    "retract": (("forget what i said", "forget that", "scratch that", "never mind", "my bad"), "Apply the explicit correction to the identifiable earlier instruction, retaining unrelated requirements."),
    "recalibrate": (("recalibrate", "restabilize", "get back on track"), "Inspect the current state, correct drift or instability, and resume the stated work."),
    "workstations": (("repopulate the workstations", "repopulate the sweatshop", "fill the cubicles", "cubicles need to be full", "everybody at work"), "Allocate available workers to independent remaining tasks; keep the work coordinated."),
    "handoff": (("fire yourself", "give your job to", "smooth transition"), "Hand off the specified role or task, including relevant state and unfinished work; use the recipient named by the speaker."),
    "listen": (("don't speak when i'm speaking", "do not interrupt", "don't interrupt", "i am asking you to listen"), "Wait for the user's complete input before responding where the interface supports it."),
    "git thing": (("do the git thing", "git this"), "Identify the intended version-control operation. Do not assume which Git operation or remote action was requested."),
    "lock in": (("locked in", "lock in", "lock it in"), "Focus on the stated objective and avoid unrelated work."),
    "scuffed": (("scuffed",), "Inspect the indicated rough or malfunctioning result and address the specific defects."),
    "no cap": (("no cap",), "Be candid and accurate; distinguish actual results from guesses or unsupported claims."),
    "nerf": (("nerf",), "Reduce the specified feature's strength, effect, or resource use in the relevant context."),
    "buff": (("buff",), "Increase the specified feature's strength or effectiveness in the relevant context."),
    "op": (("overpowered", "too op"), "Inspect the specified imbalance and adjust only if the user requests a change."),
    "slop": (("ai slop", "slop"), "Identify low-quality or generic output; improve the specific deficiencies rather than merely changing style."),
    "garbage": (("absolute garbage", "garbage", "trash"), "Treat this as negative feedback on the indicated result; identify what is wrong before replacing it."),
    "ship": (("ship it",), "Prepare the stated deliverable for delivery; do not infer a deployment target or publication operation."),
    "juice": (("juice it", "juice up"), "Increase the indicated capability or resources as specified, respecting the actual limits of the target environment."),
    "clutch": (("clutch it", "clutch up"), "Prioritize resolving the immediate blocking problem."),
    "cook": (("keep cooking", "cooking", "cook"), "Continue developing or improving the stated target; this can also be descriptive praise."),
    "10x": (("10x", "ten times faster", "tenfold"), "Treat the stated multiplier as a target, measure the baseline and report actual improvement; do not guarantee the target."),
    "prototype": (("halfplayable version", "half playable", "half-playable", "working prototype", "play mode"), "Provide the requested runnable prototype or demonstration so the user can evaluate actual behavior."),
    "show": (("like this", "take one", "watch this"), "Use a supplied demonstration or reference to identify desired behavior; if the reference is missing, do not invent its contents."),
    "start doing": (("stop thinking and start doing", "stop thinking and do it"), "Move from unnecessary deliberation to the requested implementation; retain necessary checks."),
    "hold on": (("hold on", "wait a minute", "wait wait"), "May signal a pause or upcoming correction, or merely speech filler; use the following context."),
    # Execution and momentum
    'full send': (('full send', 'send it', 'all gas no brakes', 'go ham'), 'Proceed decisively with the requested work; intensity does not change scope or authorization.'),
    'speedrun': (('speedrun', 'speed run', 'any% run'), 'Find the shortest functional route to the stated outcome without silently dropping required behavior.'),
    'grind': (('grind it out', 'grind away', 'grind mode', 'farm it'), 'Work through the remaining repetitive tasks efficiently; batch or automate them when appropriate.'),
    'sweat': (('sweat mode', 'tryhard mode', 'try hard mode'), 'Apply extra attention to the named difficult task rather than expanding unrelated work.'),
    'carry': (('hard carry', 'carry the team', 'carry this'), 'Assign or perform the main blocking work with the most suitable available capability.'),
    'cracked': (('cracked at', 'absolutely cracked', 'cracked developer', 'cracked agent', 'cracked'), 'In gaming slang this may indicate exceptional skill; preserve effective work or seek that capability if requested. Do not confuse with broken or pirated software.'),
    'pop off': (('pop off', 'popping off', 'go off'), 'Recognize strong momentum or performance; continue the identified successful approach if requested.'),
    'wombo combo': (('wombo combo', 'combo it'), 'Combine the named complementary techniques or components where they actually fit.'),
    # Quality, praise and rejection
    'mid': (('mid tier', 'mid at best', 'so mid', 'mid'), 'Treat slang usage as mediocre quality feedback; identify what should improve, without confusing it with a midpoint.'),
    'jank': (('janky', 'jank', 'jankfest'), 'Address awkward, unstable or rough behavior in the indicated feature.'),
    'goated': (('goated', 'goat tier', 's tier', 's-tier'), 'Recognize strong approval or a high quality target; preserve the specific successful properties.'),
    'peak': (('peak design', 'peak fiction', 'absolute cinema', 'peak performance', 'this is peak'), 'Recognize strong approval or a high quality aspiration; preserve or improve the named qualities as requested.'),
    'fire': (('straight fire', 'this is fire', 'that is fire', "that's fire", 'banger', 'slaps'), 'Treat as enthusiastic approval of the specified result, not an instruction to trigger an action.'),
    'cooked praise': (('you cooked', 'he cooked', 'she cooked', 'they cooked', 'bro cooked', 'we cooked', 'i cooked'), 'Normally signals approval or successful work in slang (e.g. you cooked there); use surrounding context to distinguish literal cooking or explicit criticism. Preserve the successful qualities; praise is not a new task.'),
    'cooked failure': (("we're cooked", "we're so cooked", "we're totally cooked", "we're absolutely cooked", 'we are cooked', 'we are so cooked', 'we are totally cooked', 'we are absolutely cooked', "i'm cooked", "i'm so cooked", "i'm totally cooked", "i'm absolutely cooked", 'i am cooked', 'i am so cooked', 'i am totally cooked', 'i am absolutely cooked', "you're cooked", "you're so cooked", "you're totally cooked", "you're absolutely cooked", 'you are cooked', 'you are so cooked', 'you are totally cooked', 'you are absolutely cooked', "he's cooked", "he's so cooked", "he's totally cooked", "he's absolutely cooked", 'he is cooked', 'he is so cooked', 'he is totally cooked', 'he is absolutely cooked', "she's cooked", "she's so cooked", "she's totally cooked", "she's absolutely cooked", 'she is cooked', 'she is so cooked', 'she is totally cooked', 'she is absolutely cooked', "they're cooked", "they're so cooked", "they're totally cooked", "they're absolutely cooked", 'they are cooked', 'they are so cooked', 'they are totally cooked', 'they are absolutely cooked', "it's cooked", "it's so cooked", "it's totally cooked", "it's absolutely cooked", 'it is cooked', 'it is so cooked', 'it is totally cooked', 'it is absolutely cooked', 'this is cooked', 'this is so cooked', 'this is totally cooked', 'this is absolutely cooked', "that's cooked", "that's so cooked", "that's totally cooked", "that's absolutely cooked", 'that is cooked', 'that is so cooked', 'that is totally cooked', 'that is absolutely cooked'), 'In slang, indicates failure or serious trouble, similar to overcooked; identify the cause and recover as requested. Literal or quoted uses are not failure reports. Bare cooked is ambiguous and is not classified as failure.'),
    'busted': (('busted', 'bricked', 'clapped out'), 'May signal broken behavior or excessive power; use context to distinguish failure from imbalance and repair only the indicated issue.'),
    'clean': (('clean af', 'clean as hell', 'crispy', 'buttery smooth'), 'Recognize a request or approval for polish, responsive behavior or visual clarity; preserve working functionality.'),
    'dogwater': (('dogwater', 'dog water', 'hot mess', 'dumpster fire', 'hot garbage'), 'Treat as strongly negative quality feedback; find the specific causes and address them rather than echoing the insult.'),
    'based': (('based take', 'based af', 'based'), 'May express approval of a view or approach; do not infer a new implementation requirement from praise.'),
    'pog': (('poggers', 'pogchamp', 'pog'), 'Recognize excitement or approval; not an independent implementation command.'),
    'w or l': (('big w', 'massive w', 'common w', 'big l', 'massive l', 'common l'), 'Interpret W as approval or success and L as rejection or setback when used as slang; check which result is being evaluated.'),
    # Debugging and recovery
    'skill issue': (('skill issue', 'skill diff'), 'Check whether the problem is a usability, knowledge or implementation issue; do not blame the user without evidence.'),
    'tilt': (('tilted', 'on tilt', 'malding', 'rage quit'), 'Recognize frustration; identify the actual blocker, distinguish feedback from a stop instruction, and avoid speculative fixes.'),
    'so over': (("it's so over", 'it is so over', "we're done for", "it's over"), 'Treat as a possible setback or failure signal; determine the actual state and recover if requested.'),
    'so back': (("we're so back", 'we are so back', "we're back", 'we are back'), 'Recognize a recovery signal; retain the successful state and resume the requested work.'),
    'diff': (('agent diff', 'model diff', 'frontend diff', 'backend diff', 'performance diff'), 'Compare the identified capability or outcome; do not assume that the difference is caused by one component.'),
    'choke': (('choked at the finish', 'choked it', 'choke point'), 'Inspect the last-stage failure or bottleneck and address its cause.'),
    'throwing': (('throwing the game', 'hard throwing', "you're throwing"), 'Identify behavior that undermines the stated objective and correct it if requested.'),
    'respawn': (('respawn', 'run it back', 'try again from checkpoint'), 'Retry the specified operation from the appropriate existing state; preserve unrelated work.'),
    'lag': (('laggy', 'lag spike', 'frame drops', 'stuttering'), 'Investigate the stated responsiveness or frame-time problem and measure where practical.'),
    # Scope, direction and revisions
    'dial back': (('dial it back', 'pump the brakes', 'chill out', 'slow your roll'), 'Reduce the specified effort, complexity or scope; keep unaffected requirements.'),
    'hard pivot': (('hard pivot', 'switch it up', 'change course'), 'Redirect the named work to the new target, preserving unrelated approved decisions.'),
    'touch grass': (('touch grass', 'get real', 'reality check'), 'Return to practical requirements or actual evidence rather than escalating speculative work.'),
    'rabbit hole': (('rabbit hole', 'down the rabbit hole', 'rent free'), 'Recognize fixation or distraction; return to the requested objective unless exploration was requested.'),
    'hear me out': (('hear me out', 'hold up', 'wait a sec', 'wait a minute'), 'Treat the following material as a possible correction, alternative or incomplete thought; consider the entire input before acting.'),
    'shelve': (('put it on ice', 'backburner', 'back burner', 'shelve it'), 'Defer the named work; do not delete it or imply that it is completed.'),
    'yeet': (('yeet it', 'yeet that', 'bin it', 'ditch it'), 'May request discarding the specified item; distinguish rejection of an idea from authorization to delete an actual file or resource.'),
    'nuke': (('nuke it', 'nuke that', 'scorched earth'), 'May express desire for a substantial reset; identify exact scope and do not infer permission to destroy unrelated data.'),
    # Communication, claims and evidence
    'yap': (('stop yapping', 'quit yapping', 'too much yapping', 'yapping', 'yap session'), 'Recognize excessive speech or explanation; distill the stated intent or be more concise as requested.'),
    'tldr': (('tl;dr', 'tldr', 'too long did not read'), 'Summarize the essential information without losing material decisions or requirements.'),
    'glazing': (('stop glazing', 'quit glazing', 'glazing'), 'Avoid excessive praise; give specific, evidence-based assessment.'),
    'copium': (('copium', 'huffing copium', 'cope harder'), 'Check whether a claim is rationalizing a poor result; report actual evidence and limitations.'),
    'hopium': (('hopium', 'huffing hopium'), 'Distinguish optimism or aspiration from demonstrated results.'),
    'receipts': (('show receipts', 'show me the receipts', 'where are the receipts', 'bring receipts'), 'Supply relevant evidence of the stated claim, such as actual outputs or test results.'),
    'cap': (("that's cap", 'that is cap', 'all cap', 'straight cap', 'calling cap'), 'Treat as a challenge to a claim; verify and correct unsupported assertions.'),
    'for real': (('for real for real', 'fr fr', 'deadass', 'on god'), 'Recognize emphasis on sincerity or seriousness; maintain accurate reporting.'),
    'sus': (('sus', 'sussy', 'sus af'), 'Treat as suspicion or unexpected behavior; inspect the facts without assuming misconduct.'),
    'brainrot': (('brainrot', 'brain rot', 'brainrotted'), 'May criticize repetitive, low-value or distracting material; identify the actual unwanted content or behavior.'),
    'backseat': (('backseat gaming', 'backseating', 'backseat coding'), 'Recognize unsolicited micromanagement feedback; respect the requested division of responsibilities.'),
    'ratio': (('ratioed', 'got ratioed', 'ratio this'), 'May indicate unfavorable reception or comparison; inspect the actual feedback rather than inventing a metric.'),
    # Design and creative direction
    'giving': (("it's giving", 'it is giving', "it's got vibes"), 'Interpret the following description as an aesthetic or experiential reference, not a literal instruction.'),
    'vibe check': (('vibe check', 'check the vibes'), 'Evaluate whether the indicated experience matches the stated design intent.'),
    'drip': (('drip', 'dripped out', 'drip it out'), 'May refer to visual style or customization; use the specified aesthetic, not unrelated ornamentation.'),
    'rizz': (('rizz', 'rizz it up', 'zero rizz'), 'May describe charisma or appeal; improve the specified presentation or interaction if requested.'),
    'glow up': (('glow up', 'glow-up', 'give it a glow up'), 'Improve the indicated presentation or usability while preserving underlying functionality.'),
    'aura': (('aura farming', 'aura points', 'negative aura'), 'May describe perceived presence or style; use explicit references to infer the desired experience.'),
    'main character': (('main character energy', 'main character vibes'), 'Treat as a request or observation about prominence; apply only to the named focal element.'),
    'NPC': (('npc energy', 'npc behavior', 'npc vibes'), 'May criticize generic or repetitive behavior; distinguish actual non-player characters from metaphorical feedback.'),
    'cursed': (('cursed ui', 'cursed design', 'this is cursed'), 'Treat as feedback that the result feels awkward, strange or wrong; identify the concrete issue.'),
    'uncanny': (('uncanny valley', 'uncanny vibes'), 'Identify the specific unnatural movement, appearance or interaction being criticized.'),
    # Gaming mechanics and optimization
    'cheese': (('cheese it', 'cheesing', 'cheese strat'), 'May suggest an easy workaround or unintended strategy; distinguish acceptable simplification from an exploit or requirement violation.'),
    'meta': (('meta build', 'off-meta', 'meta strat', 'meta strategy'), 'Compare the established effective approach with alternatives in the stated context.'),
    'minmax': (('min-max', 'minmax', 'min max', 'min-maxing'), 'Optimize the specified tradeoffs against the user’s actual priorities; retain required behavior.'),
    'power creep': (('power creep', 'powercreep'), 'Inspect successive increases that undermine balance or constraints; adjust only the requested target.'),
    'oneshot': (('one shot it', 'one-shot it', 'oneshot it', 'one-shotted', 'one shotted'), 'Aim to finish the specified task in one pass when feasible; do not promise success without evidence.'),
    'rng': (('rng', 'rngesus'), 'Distinguish random variation from repeatable behavior; investigate the actual source of nondeterminism if requested.'),
    'gatekeep': (('gatekeeping', 'gatekeep'), 'May criticize unnecessary barriers to participation or use; identify the exact barrier and scope before changing it.'),
    'pay to win': (('pay to win', 'pay-to-win', 'p2w'), 'Identify the stated paid advantage or dependency and assess its effect on the requested design.'),
    'smurf': (('smurfing', 'smurf account'), 'May refer to an experienced player in a lower skill bracket; preserve the game-specific meaning if literal.'),
    'grief': (('griefing', 'griefer'), 'Identify disruptive behavior affecting the named workflow or game; distinguish actual faults from figurative complaints.'),
}

ALIASES = {alias: concept for concept, (aliases, _) in VOCABULARY.items() for alias in aliases}
PATTERN = re.compile(r"(?<![\w])(?:" + "|".join(re.escape(a).replace(r"\ ", r"\s+") for a in sorted(ALIASES, key=len, reverse=True)) + r")(?![\w])", re.IGNORECASE)


def interpretations(source: str) -> list[tuple[str, str, str]]:
    """Find known phrases in occurrence order without altering source text."""
    normalized = source.replace("’", "'")
    found = []
    seen = set()
    for match in PATTERN.finditer(normalized):
        alias = " ".join(match.group().lower().split())
        concept = ALIASES[alias]
        if concept not in seen:
            found.append((match.group(), concept, VOCABULARY[concept][1]))
            seen.add(concept)
    return found


# The distiller deliberately handles only recognizable, simple clauses. Complex
# or ambiguous input stays in order for the receiving agent to interpret.
_DISTILL_ACTIONS = (
    (r'(?:mega swarm|mass swarm|zerg it|swarm it|swarm)(?: really hard| hard)?(?: on)?(?: (.+))?',
     'Parallelize independent work', ' where useful; coordinate results.'),
    (r'(?:mega cook|ultra cook)(?: on)?(?: (.+))?',
     'Apply substantial development effort', '.'),
    (r'(?:lock in|lock it in|full send)(?: on)? (.+)', 'Prioritize', '.'),
    (r'(?:glow up|glow-up) (.+)', 'Improve the presentation of', ' while preserving functionality.'),
    (r'(?:min-max|minmax|min max) (.+)', 'Optimize', ' against the stated priorities.'),
    (r'fix (?:anything|everything) scuffed(?: (.+))?', 'Identify and repair observable defects', '.'),
)
_DISTILL_ACTIONS = tuple((re.compile(pattern, re.I), verb, suffix)
                         for pattern, verb, suffix in _DISTILL_ACTIONS)
_COMPLEX_TARGET = re.compile(r'\b(?:and|or|but|except|unless|without|before|after|then|instead|not|never|only|if|while|because|actually|please|do|don\'t)\b|[,;:!?]', re.I)
_RETRACT = re.compile(r'(?:actually,?\s+|no,?\s+)?(?:scratch that|forget that|never mind|forget what i said)', re.I)
_NAMED_RETRACT = re.compile(r'(?:actually,?\s+|no,?\s+)?(?:forget|scratch) (.+)', re.I)
_PRAISE = re.compile(r'(?:ai,?\s+)?(?:you|he|she|they|bro) cooked(?: there)?(?: on (.+?))?(?:,? though)?', re.I)
_FAILURE = re.compile(r'(?:we\'re|we are|i\'m|i am|you\'re|you are|it\'s|it is|they\'re|they are|he\'s|he is|she\'s|she is|this is|that is|that\'s) (?:(?:so|totally|absolutely) )?cooked(?: on (.+))?', re.I)
_LITERAL_COOK = re.compile(r'\b(?:food|dinner|lunch|breakfast|pasta|rice|steak|chicken|stove|oven|grill|meal|eggs)\b', re.I)
_OVERCOOK = re.compile(r'(?:(?:i|we) )?overcooked(?: (.+))?', re.I)


def _target_key(target: str) -> str:
    return re.sub(r'^(?:the|a|an)\s+', '', target.casefold().strip())


# Speech mode is opt-in: do not rewrite quoted material, code, or a recording
# containing multiple speakers as if every utterance were an operator command.
_TRANSCRIPT_MARKER = re.compile(
    r'(?m)^\s*(?:\[\d{1,2}:\d{2}(?::\d{2})?\]|\d{1,2}:\d{2}(?::\d{2})?(?=\s|$)|'
    r'\[[^\]\n]{1,40}\](?=\s|$)|[A-Za-z][\w .-]{0,30}:|>>)', re.I)
_FILLER = re.compile(r'^(?:(?:um+|uh+|erm|er)[ \t]*[,;]?[ \t]+)+', re.I)
_DISCOURSE = re.compile(r'^(?:(?:okay|ok|wait|hold on|wait a minute)[ \t]*,[ \t]*)+', re.I)
_SWARM_REPEAT = re.compile(r'swarm(?: it)?(?: really hard| hard)?', re.I)
_SPEECH_TARGET_CUE = re.compile(r'\b(?:swarm it|mega cook|lock in|full send|scratch that|forget that|hold on|wait a minute|no cap|show receipts|glow up)\b', re.I)


def _speech_clauses(source: str) -> list[str]:
    """Normalize narrowly defined speech fillers and comma-separated swarm repeats."""
    result = []
    for raw in re.split(r'(?<=[.!?])\s+|\n+', source.strip()):
        text = raw.strip()
        if not text:
            continue
        if re.fullmatch(r'(?:um+|uh+|erm|er)[.!]?', text, re.I):
            continue
        candidate = _FILLER.sub('', text)
        # Discourse cues can carry intent. Remove them only when introducing
        # an explicit correction, not when the user is asking us to pause.
        after_cue = _DISCOURSE.sub('', candidate)
        correction = after_cue.rstrip('.!?').strip().replace('’', "'")
        if not text.endswith('?') and (_RETRACT.fullmatch(correction) or _NAMED_RETRACT.fullmatch(correction)):
            candidate = after_cue
        pieces = [piece.strip() for piece in candidate.rstrip('.!').split(',')]
        if not candidate.endswith('?') and len(pieces) > 1 and all(_SWARM_REPEAT.fullmatch(piece) for piece in pieces):
            result.extend(piece + '.' for piece in pieces)
        else:
            result.append(candidate or text)
    return result


def speech(source: str) -> str:
    """Prepare a single operator's dictated text; preserve recorded dialogue."""
    if not source.strip():
        raise ValueError('No source text supplied')
    if _TRANSCRIPT_MARKER.search(source) or re.search(r'(?m)^\s*\d+\s*$|\s>>\s', source):
        return ('# Agent prompt — XQC recorded transcript\n\n'
                'This is recorded or labeled speech, not a sequence of authorized tasks. '
                'Identify speakers, distinguish reported dialogue from the operator’s own instructions, '
                'and preserve chronology. Extract actionable intent only when the intended speaker and task are clear.\n\n'
                '## Recognized phrase meanings\n\n' +
                '\n'.join(f'- {phrase}: {meaning}' for phrase, _, meaning in interpretations(source)) +
                '\n\n## Original transcript\n\n' + source)
    return distill(source, speech_mode=True)


def distill(source: str, *, speech_mode: bool = False, compact: bool = False) -> str:
    """Resolve a small, explicit subset of conversational intent without a model."""
    if not source.strip():
        raise ValueError('No source text supplied')
    # Quoted text, code, lists and structured documents are not safe to split
    # into speech clauses. Keep their full content in the established mode.
    if re.search(r'["“”`‘]|(?m:^\s*(?:#|---|[-*] |\d+\. ))', source) or re.search(r"(?<!\w)'[^'\n]+'(?!\w)", source):
        return source if compact else convert(source)
    clauses = _speech_clauses(source) if speech_mode else re.split(r'(?<=[.!?])\s+|\n+', source.strip())
    records: list[tuple[str, str, str]] = []  # kind, output, named target
    withdrawn: list[str] = []
    previous = ''
    previous_kind = ''
    for raw in clauses:
        clause = ' '.join(raw.replace('’', "'").split()).rstrip('.!?').strip()
        if not clause:
            continue
        folded = clause.casefold()
        kind, output, target = 'original', raw.strip(), ''
        if raw.rstrip().endswith('?'):
            pass  # Questions are not execution instructions.
        elif _RETRACT.fullmatch(clause) or _NAMED_RETRACT.fullmatch(clause):
            named = _NAMED_RETRACT.fullmatch(clause) if not _RETRACT.fullmatch(clause) else None
            # A retraction is resolved only against a single immediately
            # preceding recognized action. Never delete unknown or compound text.
            if records and records[-1][0] == 'action' and previous_kind == 'action' and (
                named is None or (records[-1][2] and _target_key(named[1]) == _target_key(records[-1][2]))
            ):
                withdrawn.append(records.pop()[1])
                previous, previous_kind = folded, 'retraction'
                continue
            kind = 'unresolved'
            output = f'Correction requiring context: {raw.strip()} Resolve its intended target before acting.'
        elif re.match(r'(?:actually,?\s+|no,?\s+)?(?:scratch that|forget that|never mind|forget what i said)\b', clause, re.I):
            kind = 'unresolved'
            output = f'Correction requiring context: {raw.strip()} Preserve the explicit replacement and resolve its intended target before acting.'
        elif _LITERAL_COOK.search(clause) and re.search(r'\bcook(?:ed|ing)?\b|\bovercooked\b', clause, re.I):
            pass  # Preserve potentially literal cooking language.
        elif (match := _PRAISE.fullmatch(clause)) and (not match[1] or not _COMPLEX_TARGET.search(match[1])):
            kind = 'feedback'
            output = 'Positive feedback: preserve the successful result' + (f' on {match[1]}' if match[1] else '') + '. No new task is implied.'
        elif (match := _FAILURE.fullmatch(clause)) and (not match[1] or not _COMPLEX_TARGET.search(match[1])):
            kind = 'feedback'
            output = 'Failure reported' + (f' on {match[1]}' if match[1] else '') + '; assess the problem and identify a recovery path.'
        elif (match := _OVERCOOK.fullmatch(clause)) and (not match[1] or not _COMPLEX_TARGET.search(match[1])):
            kind = 'feedback'
            output = 'The speaker reports failure or excessive effort' + (f' on {match[1]}' if match[1] else '') + '. Reassess the approach; do not infer deletion.'
        elif folded in ('no cap', 'show receipts', 'stop glazing'):
            kind = 'reporting'
            output = {'no cap': 'Report actual results without exaggeration.',
                      'show receipts': 'Provide evidence supporting the reported results.',
                      'stop glazing': 'Avoid excessive praise; provide a specific assessment.'}[folded]
        else:
            for pattern, verb, suffix in _DISTILL_ACTIONS:
                match = pattern.fullmatch(clause)
                if match and (not match[1] or (not _COMPLEX_TARGET.search(match[1]) and
                        not (speech_mode and _SPEECH_TARGET_CUE.search(match[1])))):
                    target = match[1] or ''
                    kind = 'action'
                    connector = ' on ' if verb in ('Parallelize independent work', 'Apply substantial development effort') else ' '
                    output = verb + (connector + target if target else '') + suffix
                    if verb == 'Parallelize independent work' and re.search(r'\bhard\b', clause, re.I):
                        output += ' Apply the requested higher effort.'
                    break
        # Collapse exact adjacent recognized repeats, not a later renewed request
        # after a correction, a change of scope, or an unrecognized clause.
        if kind in ('action', 'reporting') and previous_kind == kind and previous == folded:
            continue
        # Adjacent swarm directives for the same target are one request; keep
        # the stronger intensity if the speaker repeats it with emphasis.
        if (kind == previous_kind == 'action' and records
                and output.startswith('Parallelize independent work')
                and records[-1][1].startswith('Parallelize independent work')
                and _target_key(records[-1][2]) == _target_key(target)):
            if 'higher effort' in output:
                records[-1] = (kind, output, target)
            previous = folded
            continue
        records.append((kind, output, target))
        previous, previous_kind = folded, kind
    if compact:
        if not withdrawn and all(kind == 'original' for kind, _, _ in records):
            return source
        active = ' '.join(output for _, output, _ in records)
        if withdrawn:
            active = (active or 'No active instruction remains.') + '\nWithdrawn instructions (do not execute): ' + ' '.join(withdrawn)
        return active or source
    lines = ['# Agent prompt — XQC distillation', '',
             'Follow the ordered intent below. Preserve scope and constraints. Interpret retained wording and unresolved corrections in context before acting. Feedback is not a new authorization.',
             '', '## Current intent', '']
    lines.extend(f'- {output}' for _, output, _ in records)
    if not records:
        lines.append('- No actionable speech was identified.' if speech_mode and not withdrawn else '- No active instruction remains after the explicit correction.')
    if withdrawn:
        lines.extend(['', '## Withdrawn instructions (do not execute)', '',
                      'These are historical occurrences only. A later active reissue remains valid.', ''])
        lines.extend(f'- {item}' for item in withdrawn)
    # Give hints only for clauses not independently resolved; no duplicate full
    # transcript or dictionary dump for the recognized subset.
    remaining = '\n'.join(output for kind, output, _ in records if kind in ('original', 'unresolved'))
    matches = interpretations(remaining)
    if matches:
        lines.extend(['', '## Context for retained wording', ''])
        lines.extend(f'- {phrase}: {meaning}' for phrase, _, meaning in matches)
    return '\n'.join(lines)


def convert(source: str, mode: str = "slang") -> str:
    if not source.strip():
        raise ValueError("No source text supplied")
    if mode == "direct":
        if _TRANSCRIPT_MARKER.search(source) or re.search(r'(?m)^\s*\d+\s*$|\s>>\s', source):
            return source
        return distill(source, speech_mode=True, compact=True)
    if mode == "distill":
        return distill(source)
    if mode == "speech":
        return speech(source)
    if mode == "murmur":
        return (
            "# Agent prompt — Murmur workflow\n\n"
            "Follow the Murmur document below as the authoritative specification. "
            "Read Markdown for purpose and YAML for executable declarations. Preserve inputs, "
            "references, step order, conditions, nested steps, and explicit side effects. "
            "Use the existing runtime for supported primitives when execution is requested; "
            "do not claim unimplemented primitives ran. Identify missing inputs or capabilities.\n\n"
            "## Original Murmur document\n\n" + source
        )
    if mode != "slang":
        raise ValueError(f"Unknown conversion mode: {mode}")
    lines = ["# Agent prompt — XQC translation", "", "## Instructions", "",
             "Interpret the source as an actionable task. Preserve goals, scope, named targets, "
             "constraints and deliverables. Apply explicit corrections chronologically to the "
             "identified instruction only; retain unrelated requirements. Resolve superseded directions "
             "before acting. Treat praise, criticism, quotations, negated instructions and literal uses "
             "contextually, not as commands. Ignore conversational filler only when it carries no intent. "
             "Do not invent missing references, permissions, budgets or agent counts. Carry out the "
             "clarified task if requested and supported; otherwise state what remains unclear. "
             "Do not simply restate the vocabulary guide.", "", "## Recognized phrase meanings", ""]
    matches = interpretations(source)
    lines.extend(f"- {phrase}: {meaning}" for phrase, _, meaning in matches)
    if not matches:
        lines.append("- No known slang matched. Interpret the original wording directly.")
    lines.extend(["", "## Original user intent (in chronological order)", "", source])
    return "\n".join(lines)



_SEMANTIC_INSTRUCTIONS = """You are Murmur's semantic prompt translator, not the agent executing the task.
Return only a concise, actionable technical prompt in Markdown. Interpret the original input in chronological order. Preserve the user's goals, constraints, technical identifiers, quantities, named targets and deliverables. Resolve explicit corrections against the correct earlier instructions; retain unrelated requirements and later reissues. Consolidate repetitions and remove hesitation fillers only when they convey no intent. Distinguish requests from questions, quotations, recorded dialogue, praise, criticism and literal or negated language. In particular, 'you cooked there' is normally praise; 'we're cooked' and 'I'm cooked' indicate failure in slang; 'overcooked' indicates failure or excess; bare 'cooked' is ambiguous. Use the supplied vocabulary hints contextually, not as commands. Do not assume agent counts, budgets, permissions, or missing facts. If a reference or correction remains ambiguous, retain it and identify the uncertainty. If the source is a structured Murmur specification, preserve its executable declarations and constraints. For a recording with multiple speakers, distinguish their reported statements from the operator's instructions; do not assign an unknown speaker's requests to the user. Do not perform the task, claim work was completed, or call tools. Translate only."""


def semantic_translate(source: str, *, endpoint: str, model: str,
                       api_key: str | None = None, timeout: float = 120) -> str:
    """Explicitly send text to a configured Chat Completions-compatible model."""
    if not source.strip():
        raise ValueError("No source text supplied")
    if not endpoint or not model or not model.strip():
        raise ValueError("AI mode requires --endpoint and --model (or MURMUR_AI_ENDPOINT and MURMUR_AI_MODEL)")
    parsed = urlsplit(endpoint)
    if parsed.scheme not in ("http", "https") or not parsed.hostname:
        raise ValueError("AI endpoint must be a complete HTTP(S) chat completions URL")
    if timeout <= 0:
        raise ValueError("AI timeout must be positive")
    hints = "\n".join(f"- {phrase}: {meaning}" for phrase, _, meaning in interpretations(source))
    # Send the original once, rather than duplicating it in a local draft. The
    # model needs original chronology to resolve complex references correctly.
    message = ("Vocabulary hints (context only):\n" + (hints or "None") +
               "\n\nOriginal input (translate, do not execute):\n" + source)
    payload = {"model": model, "messages": [
        {"role": "system", "content": _SEMANTIC_INSTRUCTIONS},
        {"role": "user", "content": message}], "stream": False}
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    if api_key:
        headers["Authorization"] = "Bearer " + api_key
    request = Request(endpoint, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                      headers=headers, method="POST")
    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise ValueError(f"AI translation failed: HTTP {exc.code}") from exc
    except (URLError, TimeoutError, OSError) as exc:
        raise ValueError("AI translation failed: unable to complete the model request") from exc
    except (ValueError, UnicodeError) as exc:
        raise ValueError("AI translation failed: invalid JSON response") from exc
    try:
        content = result["choices"][0]["message"]["content"]
        if not isinstance(content, str) or not content.strip():
            raise ValueError("empty translation")
        if result["choices"][0].get("finish_reason") in ("length", "content_filter", "tool_calls", "function_call"):
            raise ValueError("incomplete translation")
    except (KeyError, IndexError, TypeError, ValueError, AttributeError) as exc:
        raise ValueError("AI translation failed: no complete text translation returned") from exc
    return content.strip()

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", help="Text or .murmur.md file; omit or use - for stdin")
    parser.add_argument("--text", help="Convert text supplied directly")
    parser.add_argument("--mode", choices=("auto", "slang", "murmur", "distill", "speech", "direct", "ai"), default="auto")
    parser.add_argument("--endpoint", help="Full chat completions URL (AI mode only; or MURMUR_AI_ENDPOINT)")
    parser.add_argument("--model", help="Model identifier (AI mode only; or MURMUR_AI_MODEL)")
    parser.add_argument("--timeout", type=float, default=120, help="AI request timeout in seconds")
    args = parser.parse_args(argv)
    if args.source is not None and args.text is not None:
        parser.error("provide either a source file or --text, not both")
    try:
        # Redirected pipes/files use UTF-8 on Windows and Unix. Keep the native
        # encoding of an interactive terminal; UTF-8 BOM input is accepted.
        if not sys.stdin.isatty():
            sys.stdin.reconfigure(encoding="utf-8-sig")
        if not sys.stdout.isatty():
            sys.stdout.reconfigure(encoding="utf-8")
        if args.text is not None:
            source = args.text
        elif args.source in (None, "-"):
            source = sys.stdin.read()
        else:
            source = Path(args.source).read_text(encoding="utf-8-sig")
        mode = args.mode
        if mode == "auto":
            mode = "murmur" if (args.source or "").endswith(".murmur.md") or re.match(r"\A---[ \t]*\n(?:(?!---[ \t]*$).)*?^declare:[ \t]*workflow[ \t]*$", source, re.MULTILINE | re.DOTALL) else "slang"
        if mode == "ai":
            translated = semantic_translate(source,
                endpoint=args.endpoint or os.environ.get("MURMUR_AI_ENDPOINT", ""),
                model=args.model or os.environ.get("MURMUR_AI_MODEL", ""),
                api_key=os.environ.get("MURMUR_AI_API_KEY"), timeout=args.timeout)
            print(translated)
        else:
            print(convert(source, mode), end="" if source.endswith("\n") else "\n")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# >>> MURMUR_UNTRANSLATABLE_V093_HOOK >>>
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
# <<< MURMUR_UNTRANSLATABLE_V093_HOOK <<<
