import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
from xqc import convert, interpretations


class XqcTests(unittest.TestCase):
    def test_swarm(self):
        self.assertIn("parallel", convert("Swarm it on the map."))

    def test_mega_cook_longest(self):
        self.assertEqual([m[1] for m in interpretations("Mega cooking on cars")], ["mega cook"])

    def test_corrections_preserved(self):
        source = "Mega cook the blueprints. Forget that. I overcooked. Just make the roads."
        prompt = convert(source)
        self.assertIn(source, prompt)
        self.assertIn("explicit corrections", prompt)

    def test_cook_literal_and_negation_preserved(self):
        source = 'Do not swarm. The string is "cook". Cook dinner.'
        prompt = convert(source)
        self.assertIn(source, prompt)
        self.assertIn("negated instructions", prompt)

    def test_phrase_boundaries(self):
        self.assertEqual(interpretations("scaffold cookbook buffoon"), [])

    def test_unicode_and_whitespace(self):
        self.assertEqual([m[1] for m in interpretations("Don’t speak when I’m speaking. MEGA   COOK!")], ["listen", "mega cook"])

    def test_no_match(self):
        self.assertIn("No known slang matched", convert("Build a calculator."))

    def test_ambiguous_git(self):
        self.assertIn("Do not assume which Git operation", convert("Do the Git thing."))

    def test_murmur_document(self):
        source = (ROOT / "examples/repeat_chorus.murmur.md").read_text()
        prompt = convert(source, "murmur")
        self.assertTrue(prompt.endswith(source))
        self.assertIn("nested steps", prompt)
        self.assertNotIn("Recognized phrase meanings", prompt)

    def test_empty(self):
        with self.assertRaises(ValueError):
            convert("  ")

    def test_cli_stdin(self):
        result = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py")], input="Lock in on login.", encoding="utf-8", capture_output=True, check=True)
        self.assertIn("Focus on the stated objective", result.stdout)

    def test_cli_murmur(self):
        result = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), str(ROOT / "examples/daily_note.murmur.md")], encoding="utf-8", capture_output=True, check=True)
        self.assertIn("Murmur workflow", result.stdout)

    def test_reference_and_multiplier(self):
        prompt = convert("Watch this. Make it 10x faster.")
        self.assertIn("measure the baseline", prompt)
        self.assertIn("reference is missing", prompt)

    def test_parallel_corrections(self):
        source = "Zerg it. Swarm a little bit less. End swarm."
        self.assertEqual([m[1] for m in interpretations(source)], ["swarm", "reduce swarm", "end swarm"])
        self.assertIn(source, convert(source))

    def test_cli_no_side_effects(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "must_not_exist.txt"
            source = f'---\ndeclare: workflow\n---\n```yaml\nsteps:\n  - write:\n      path: {target}\n      content: hi\n```'
            subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), "--mode", "murmur"], input=source, encoding="utf-8", capture_output=True, check=True)
            self.assertFalse(target.exists())


    def test_expanded_vocabulary_concepts(self):
        cases = [('full send', 'full send'),
         ('speedrun', 'speedrun'),
         ('grind it out', 'grind'),
         ('sweat mode', 'sweat'),
         ('hard carry', 'carry'),
         ('cracked at', 'cracked'),
         ('pop off', 'pop off'),
         ('wombo combo', 'wombo combo'),
         ('mid tier', 'mid'),
         ('janky', 'jank'),
         ('goated', 'goated'),
         ('peak design', 'peak'),
         ('straight fire', 'fire'),
         ('you cooked', 'cooked praise'),
         ("we're cooked", 'cooked failure'),
         ('busted', 'busted'),
         ('clean af', 'clean'),
         ('dogwater', 'dogwater'),
         ('based take', 'based'),
         ('poggers', 'pog'),
         ('big w', 'w or l'),
         ('skill issue', 'skill issue'),
         ('tilted', 'tilt'),
         ("it's so over", 'so over'),
         ("we're so back", 'so back'),
         ('agent diff', 'diff'),
         ('choked at the finish', 'choke'),
         ('throwing the game', 'throwing'),
         ('respawn', 'respawn'),
         ('laggy', 'lag'),
         ('dial it back', 'dial back'),
         ('hard pivot', 'hard pivot'),
         ('touch grass', 'touch grass'),
         ('rabbit hole', 'rabbit hole'),
         ('hear me out', 'hear me out'),
         ('put it on ice', 'shelve'),
         ('yeet it', 'yeet'),
         ('nuke it', 'nuke'),
         ('stop yapping', 'yap'),
         ('tl;dr', 'tldr'),
         ('stop glazing', 'glazing'),
         ('copium', 'copium'),
         ('hopium', 'hopium'),
         ('show receipts', 'receipts'),
         ("that's cap", 'cap'),
         ('for real for real', 'for real'),
         ('sus', 'sus'),
         ('brainrot', 'brainrot'),
         ('backseat gaming', 'backseat'),
         ('ratioed', 'ratio'),
         ("it's giving", 'giving'),
         ('vibe check', 'vibe check'),
         ('drip', 'drip'),
         ('rizz', 'rizz'),
         ('glow up', 'glow up'),
         ('aura farming', 'aura'),
         ('main character energy', 'main character'),
         ('npc energy', 'NPC'),
         ('cursed ui', 'cursed'),
         ('uncanny valley', 'uncanny'),
         ('cheese it', 'cheese'),
         ('meta build', 'meta'),
         ('min-max', 'minmax'),
         ('power creep', 'power creep'),
         ('one shot it', 'oneshot'),
         ('rng', 'rng'),
         ('gatekeeping', 'gatekeep'),
         ('pay to win', 'pay to win'),
         ('smurfing', 'smurf'),
         ('griefing', 'grief')]
        for phrase, concept in cases:
            with self.subTest(phrase=phrase):
                self.assertEqual([m[1] for m in interpretations(phrase)], [concept])

    def test_cooked_approval_vs_failure(self):
        self.assertEqual([m[1] for m in interpretations("You cooked. We're so cooked.")], ["cooked praise", "cooked failure"])

    def test_expanded_mixed_request(self):
        source = "Full send on gameplay. The UI is mid. Stop glazing. Scratch that. Glow up the UI. Show receipts."
        prompt = convert(source)
        self.assertTrue(prompt.endswith(source))
        self.assertIn("Resolve superseded directions", prompt)
        self.assertEqual([m[1] for m in interpretations(source)], ["full send", "mid", "glazing", "retract", "glow up", "receipts"])

    def test_expanded_praise_literal_negation(self):
        source = 'The value is "mid". Do not full send. You cooked.'
        prompt = convert(source)
        self.assertIn(source, prompt)
        self.assertIn("literal uses", prompt)
        self.assertIn("approval", prompt)

    def test_windows_legacy_pipe_encoding(self):
        env = dict(os.environ, PYTHONIOENCODING="cp1252")
        source = "Lock in on login. We’re cooked on 測試."
        result = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py")],
                                input=source.encode("utf-8"), capture_output=True, env=env, check=True)
        self.assertIn(source, result.stdout.decode("utf-8"))

    def test_cooked_and_overcooked_failure(self):
        for phrase, concept in [("We’re cooked", "cooked failure"), ("I'm cooked", "cooked failure"),
                                ("I am cooked", "cooked failure"), ("we are cooked", "cooked failure"),
                                ("We're so cooked", "cooked failure"), ("They are cooked", "cooked failure"),
                                ("It is cooked", "cooked failure"), ("Overcooked", "overcook"),
                                ("I overcooked", "overcook")]:
            with self.subTest(phrase=phrase):
                match = interpretations(phrase)[0]
                self.assertEqual(match[1], concept)
                self.assertIn("failure", match[2].lower())
        self.assertEqual([m[1] for m in interpretations("Let him cook. Mega cook.")],
                         ["let cook", "mega cook"])

    def test_bare_cooked_is_not_failure(self):
        for phrase in ["Cooked", "cooked food", "The cooked result", "The word cooked"]:
            with self.subTest(phrase=phrase):
                self.assertEqual(interpretations(phrase), [])

    def test_cooked_praise_and_failure_in_one_transcript(self):
        source = "AI, you cooked there. But we're cooked on frame drops. I overcooked the backend."
        self.assertEqual([m[1] for m in interpretations(source)],
                         ["cooked praise", "cooked failure", "lag", "overcook"])
        self.assertIn("approval", convert(source))
        self.assertTrue(convert(source).endswith(source))

    def test_cooking_context_not_a_destructive_instruction(self):
        source = 'We are not cooked. It is cooked in the oven. AI, you cooked there.'
        prompt = convert(source)
        self.assertIn("literal uses", prompt)
        self.assertIn("negated instructions", prompt)
        self.assertTrue(prompt.endswith(source))
        self.assertEqual([m[1] for m in interpretations("We are not cooked.")], [])

    def test_spoken_corrections_and_repetitions(self):
        source = "Swarm it. Swarm it! Hold on. No, forget that. Lock it in on gameplay."
        matches = interpretations(source)
        self.assertEqual([m[1] for m in matches], ["swarm", "hold on", "retract", "lock in"])
        prompt = convert(source)
        self.assertTrue(prompt.endswith(source))
        self.assertIn("identified instruction only", prompt)

    def test_utf8_bom_file(self):
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "dictation.txt"
            path.write_text("We’re cooked.", encoding="utf-8-sig")
            result = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), str(path)],
                                    encoding="utf-8", capture_output=True, check=True)
            self.assertIn("We’re cooked.", result.stdout)
            self.assertNotIn("\ufeff", result.stdout)


if __name__ == "__main__":
    unittest.main()
