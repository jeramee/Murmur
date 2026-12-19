"""Configurable spoken-command phrases and exact-phrase recognition.

Recognition returns action identifiers only. Callers remain responsible for
deciding whether an action is supported and authorized.
"""
import json
import unicodedata
from pathlib import Path

from intent_reference import USER_VOCABULARY


ACTION_LABELS = {
    'start_listening': 'Start listening',
    'pause_listening': 'Pause listening',
    'resume_listening': 'Resume listening',
    'paragraph_break': 'Paragraph break',
    'new_prompt_section': 'New prompt section',
    'submit_to_ai': 'Submit to AI',
    'stop_session': 'Stop session',
    'correction_mode': 'Correction mode',
}

PRESETS = {
    'mentat_v1': {
        'label': 'Mentat Protocol v1',
        'phrases': {
            'start_listening': 'Initiate computation',
            'pause_listening': 'Suspend computation',
            'resume_listening': 'Resume computation',
            'paragraph_break': 'New quadrant',
            'new_prompt_section': 'New sector',
            'submit_to_ai': 'Copy transmission',
            'stop_session': 'End transmission',
            'correction_mode': 'Revise projection',
        },
    },
    'street': {
        'label': 'Street Protocol',
        'phrases': {
            'start_listening': 'Open the block',
            'pause_listening': 'Lay low',
            'resume_listening': 'Back in business',
            'paragraph_break': 'Cut a new verse',
            'new_prompt_section': 'Next hustle',
            'submit_to_ai': 'Send the package',
            'stop_session': 'Close up shop',
            'correction_mode': 'Run that back',
        },
    },
}


def normalize_phrase(text):
    """Normalize case and whitespace, then remove surrounding punctuation."""
    value = ' '.join(str(text).split()).casefold()
    start, end = 0, len(value)
    while start < end and unicodedata.category(value[start]).startswith('P'):
        start += 1
    while end > start and unicodedata.category(value[end - 1]).startswith('P'):
        end -= 1
    return value[start:end].strip()


class VoiceCommandSettings:
    """Persist a selected preset and per-preset phrase overrides as JSON."""

    def __init__(self, path=None):
        self.path = Path(path) if path is not None else USER_VOCABULARY.with_name('voice_commands.json')
        self.selected_preset = 'mentat_v1'
        self.overrides = {}
        self._load()

    def _load(self):
        try:
            data = json.loads(self.path.read_text(encoding='utf-8'))
        except FileNotFoundError:
            return
        selected = data.get('selected_preset')
        overrides = data.get('overrides', {})
        if selected not in PRESETS or not isinstance(overrides, dict):
            raise ValueError('Invalid voice command settings')
        self.selected_preset = selected
        self.overrides = {}
        for preset, phrases in overrides.items():
            if preset not in PRESETS or not isinstance(phrases, dict):
                raise ValueError('Invalid voice command overrides')
            self.overrides[preset] = self._validate_phrases(preset, phrases)

    @staticmethod
    def _validate_phrases(preset, phrases):
        unknown = set(phrases) - set(ACTION_LABELS)
        if unknown:
            raise ValueError('Unknown voice command action')
        result = {}
        for action, phrase in phrases.items():
            if not isinstance(phrase, str) or not phrase.strip() or '\n' in phrase or '\r' in phrase:
                raise ValueError('Each command phrase must be a non-empty single line')
            result[action] = phrase.strip()
        merged = dict(PRESETS[preset]['phrases'])
        merged.update(result)
        keys = [normalize_phrase(phrase) for phrase in merged.values()]
        if '' in keys or len(keys) != len(set(keys)):
            raise ValueError('Command phrases must be distinct and non-empty')
        return result

    def phrases(self, preset=None):
        preset = preset or self.selected_preset
        if preset not in PRESETS:
            raise ValueError('Unknown voice command preset')
        result = dict(PRESETS[preset]['phrases'])
        result.update(self.overrides.get(preset, {}))
        return result

    def snapshot(self):
        return {
            'selected_preset': self.selected_preset,
            'presets': {key: value['label'] for key, value in PRESETS.items()},
            'actions': dict(ACTION_LABELS),
            'phrases': self.phrases(),
            'phrases_by_preset': {key: self.phrases(key) for key in PRESETS},
        }

    def update(self, selected_preset=None, phrases=None, reset=False):
        preset = self.selected_preset if selected_preset is None else selected_preset
        if preset not in PRESETS:
            raise ValueError('Unknown voice command preset')
        if phrases is not None and not isinstance(phrases, dict):
            raise ValueError('Phrases must be an object')
        supplied = {} if reset else (phrases if phrases is not None else self.overrides.get(preset, {}))
        validated = self._validate_phrases(preset, supplied)
        changed = {key: value for key, value in validated.items()
                   if value != PRESETS[preset]['phrases'][key]}
        overrides = {key: dict(value) for key, value in self.overrides.items()}
        if changed:
            overrides[preset] = changed
        else:
            overrides.pop(preset, None)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps({
            'selected_preset': preset,
            'overrides': overrides,
        }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        self.selected_preset = preset
        self.overrides = overrides
        return self.snapshot()

    def recognize(self, text):
        """Return a configured action for an exact phrase, or preserve input."""
        normalized = normalize_phrase(text)
        matches = [action for action, phrase in self.phrases().items()
                   if normalize_phrase(phrase) == normalized]
        if len(matches) == 1:
            return {'recognized': True, 'action_id': matches[0], 'text': text}
        return {'recognized': False, 'action_id': None, 'text': text}
