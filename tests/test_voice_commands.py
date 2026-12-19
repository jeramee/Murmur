"""Functional checks for configurable voice-command phrases."""
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime'))
from voice_commands import ACTION_LABELS, PRESETS, VoiceCommandSettings


class VoiceCommandTests(unittest.TestCase):
    def test_approved_presets_share_stable_action_identifiers(self):
        with tempfile.TemporaryDirectory() as directory:
            settings = VoiceCommandSettings(Path(directory) / 'voice_commands.json')
            self.assertEqual(set(PRESETS['mentat_v1']['phrases']), set(ACTION_LABELS))
            self.assertEqual(set(PRESETS['street']['phrases']), set(ACTION_LABELS))
            for action in ACTION_LABELS:
                mentat_phrase = PRESETS['mentat_v1']['phrases'][action]
                street_phrase = PRESETS['street']['phrases'][action]
                settings.update('mentat_v1')
                self.assertEqual(settings.recognize(mentat_phrase)['action_id'], action)
                settings.update('street')
                self.assertEqual(settings.recognize(street_phrase)['action_id'], action)
        self.assertEqual(PRESETS['mentat_v1']['phrases']['submit_to_ai'], 'Copy transmission')
        self.assertEqual(PRESETS['street']['phrases']['submit_to_ai'], 'Send the package')

    def test_exact_phrase_case_punctuation_and_unrecognized_text(self):
        settings = VoiceCommandSettings(Path(tempfile.gettempdir()) / 'murmur-voice-test-recognition.json')
        self.assertEqual(settings.recognize('  “INITIATE computation!”  '), {
            'recognized': True, 'action_id': 'start_listening', 'text': '  “INITIATE computation!”  '
        })
        for text in ('Please initiate computation', 'computation', 'Initiate computations',
                     'Swarm the city map.'):
            result = settings.recognize(text)
            self.assertFalse(result['recognized'], text)
            self.assertIsNone(result['action_id'])
            self.assertEqual(result['text'], text)

    def test_override_selection_and_restart_persistence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'voice_commands.json'
            settings = VoiceCommandSettings(path)
            settings.update('street', {'start_listening': 'Begin dictation'})
            restarted = VoiceCommandSettings(path)
            self.assertEqual(restarted.selected_preset, 'street')
            self.assertEqual(restarted.phrases()['start_listening'], 'Begin dictation')
            self.assertEqual(restarted.recognize('“begin dictation.”')['action_id'], 'start_listening')
            self.assertEqual(restarted.recognize('Open the block')['recognized'], False)

    def test_rejects_empty_and_conflicting_phrases(self):
        with tempfile.TemporaryDirectory() as directory:
            settings = VoiceCommandSettings(Path(directory) / 'voice_commands.json')
            with self.assertRaises(ValueError):
                settings.update('mentat_v1', {'start_listening': ' '})
            with self.assertRaises(ValueError):
                settings.update('mentat_v1', {'start_listening': 'Suspend computation'})


if __name__ == '__main__':
    unittest.main()
