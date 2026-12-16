import os
import io
import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from unittest.mock import patch
from urllib.error import HTTPError, URLError
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
from xqc import convert, interpretations, distill, speech, semantic_translate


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


    def test_distill_resolves_named_correction_and_praise(self):
        prompt = distill("Swarm it. Swarm it really hard. Mega cook the cars. Actually, forget the cars. I overcooked. Lock in on gameplay. We're cooked on frame rates. AI, you cooked on the terrain, though.")
        active, withdrawn = prompt.split("## Withdrawn instructions (do not execute)")
        self.assertEqual(active.count("Parallelize independent work"), 1)
        self.assertIn("higher effort", active)
        self.assertNotIn("cars", active)
        self.assertIn("cars", withdrawn)
        self.assertIn("Prioritize gameplay", active)
        self.assertIn("Failure reported on frame rates", active)
        self.assertIn("Positive feedback: preserve the successful result on the terrain", active)

    def test_distill_immediate_correction_preserves_earlier_target(self):
        prompt = distill("Swarm it on the city map. Mega cook the cars. Scratch that. Lock in on gameplay.")
        active, withdrawn = prompt.split("## Withdrawn instructions (do not execute)")
        self.assertIn("city map", active)
        self.assertNotIn("cars", active)
        self.assertIn("cars", withdrawn)

    def test_distill_ambiguous_correction_preserved(self):
        source = "Min-max load times. Scratch that: no shortcuts on controls. Glow up the UI."
        prompt = distill(source)
        self.assertIn("Optimize load times", prompt)
        self.assertIn("Scratch that: no shortcuts on controls", prompt)
        self.assertIn("Correction requiring context", prompt)
        self.assertNotIn("Withdrawn instructions", prompt)

    def test_distill_compound_and_mismatched_retraction_preserved(self):
        for source in ("Mega cook the cars and roads. Forget the roads.", "Mega cook the cars. Forget the roads."):
            with self.subTest(source=source):
                prompt = distill(source)
                self.assertIn("Correction requiring context", prompt)
                self.assertNotIn("Withdrawn instructions", prompt)
                self.assertIn("cars", prompt)

    def test_distill_repeated_request_after_cancellation(self):
        prompt = distill("Mega cook the cars. Scratch that. Mega cook the cars.")
        active, withdrawn = prompt.split("## Withdrawn instructions (do not execute)")
        self.assertIn("cars", active)
        self.assertIn("cars", withdrawn)
        self.assertIn("A later active reissue remains valid", withdrawn)

    def test_distill_exact_repetitions_and_changed_targets(self):
        prompt = distill("Swarm it on roads. Swarm it on roads! Swarm it on bridges.")
        self.assertEqual(prompt.count("Parallelize independent work"), 2)
        self.assertIn("roads", prompt)
        self.assertIn("bridges", prompt)

    def test_distill_cooking_context(self):
        prompt = distill("Cooked. We're not cooked. I'm cooked. You cooked there. I overcooked the pasta.")
        self.assertIn("- Cooked.", prompt)
        self.assertIn("We're not cooked.", prompt)
        self.assertEqual(prompt.count("Failure reported"), 1)
        self.assertIn("Positive feedback", prompt)
        self.assertIn("I overcooked the pasta.", prompt)
        self.assertNotIn("speaker reports failure", prompt)

    def test_distill_quotes_and_structured_text_fallback(self):
        for source in ('The literal string is "swarm it". Scratch that.', '# Notes\n- Swarm it.\n- Scratch that.', "He said 'Swarm it. Mega cook the cars.'"):
            with self.subTest(source=source):
                self.assertEqual(distill(source), convert(source))

    def test_distill_negation_and_question(self):
        prompt = distill("Do not swarm. Swarm it? Lock in on login without changing the API.")
        self.assertIn("Do not swarm.", prompt)
        self.assertIn("Swarm it?", prompt)
        self.assertIn("without changing the API", prompt)
        self.assertNotIn("- Parallelize independent work", prompt)
        self.assertNotIn("- Prioritize", prompt)

    def test_distill_cli_stdin_and_original_mode(self):
        source = "Lock in on gameplay. No cap."
        cmd = [sys.executable, str(ROOT / "runtime/xqc.py")]
        result = subprocess.run(cmd + ["--mode", "distill"], input=source, encoding="utf-8", capture_output=True, check=True)
        self.assertIn("Prioritize gameplay", result.stdout)
        self.assertNotIn("Recognized phrase meanings", result.stdout)
        self.assertEqual(convert(source, "distill"), distill(source))
        self.assertTrue(convert(source).endswith(source))

    def test_distill_empty(self):
        with self.assertRaises(ValueError):
            distill("  ")

    def test_distill_unknown_and_reporting(self):
        prompt = distill("Use SQLite. Stop glazing. Show receipts. No cap.")
        self.assertIn("Use SQLite.", prompt)
        self.assertIn("Avoid excessive praise", prompt)
        self.assertIn("Provide evidence", prompt)
        self.assertIn("Report actual results", prompt)


    def test_speech_fillers_repeats_and_correction(self):
        prompt = speech("Um, swarm it, swarm it really hard. Uh, mega cook the cars. Wait, actually, forget the cars. Lock in on gameplay.")
        active, withdrawn = prompt.split("## Withdrawn instructions (do not execute)")
        self.assertEqual(active.count("Parallelize independent work"), 1)
        self.assertIn("higher effort", active)
        self.assertIn("Prioritize gameplay", active)
        self.assertNotIn("cars", active)
        self.assertIn("cars", withdrawn)

    def test_speech_cooking_meanings(self):
        prompt = speech("Um, AI, you cooked there. Uh, we're cooked on frame rates. I'm cooked. Cooked. I overcooked the backend.")
        self.assertIn("Positive feedback", prompt)
        self.assertEqual(prompt.count("Failure reported"), 2)
        self.assertIn("- Cooked.", prompt)
        self.assertIn("failure or excessive effort on the backend", prompt)

    def test_speech_pause_negation_questions_and_numbers(self):
        prompt = speech("Hold on. Um, do not swarm. Swarm it? Keep 32 GB. Use version 1.5. Wait, how does it work?")
        for part in ("Hold on.", "do not swarm.", "Swarm it?", "32 GB", "1.5", "Wait, how does it work?"):
            self.assertIn(part, prompt)
        self.assertNotIn("- Parallelize independent work", prompt)

    def test_speech_ambiguous_and_unpunctuated_requests(self):
        for source in ("Swarm it on roads mega cook the cars", "Mega cook the cars. Hold on. Forget the roads.", "Min-max load times. Wait, scratch that: no shortcuts on controls."):
            with self.subTest(source=source):
                prompt = speech(source)
                self.assertNotIn("Withdrawn instructions", prompt)
                self.assertIn("cars" if "cars" in source else "no shortcuts on controls", prompt)

    def test_speech_recorded_dialogue_preserved(self):
        for source in ("[Matt] Swarm it.\n[xQc] Forget that.", "0:51\nSwarm it.\n1:36\nForget that.", "User: Swarm it.\nAssistant: Forget that.", "Swarm it. >> Forget that."):
            with self.subTest(source=source):
                prompt = speech(source)
                self.assertTrue(prompt.endswith(source))
                self.assertIn("recorded transcript", prompt)
                self.assertNotIn("Withdrawn instructions", prompt)

    def test_speech_quoted_and_structured_material(self):
        for source in ('The literal string is "swarm it". Scratch that.', '# Notes\n- Swarm it.\n- Scratch that.'):
            with self.subTest(source=source):
                self.assertTrue(speech(source).endswith(source))

    def test_speech_filler_only(self):
        self.assertIn("No actionable speech", speech("Um. Uh."))
        self.assertIn("Okay.", speech("Okay."))
        with self.assertRaises(ValueError):
            speech(" ")

    def test_speech_long_form_order(self):
        source = " ".join(f"Um, lock in on module {n}. No cap." for n in range(300))
        prompt = speech(source)
        self.assertEqual(prompt.count("- Prioritize module "), 300)
        self.assertLess(prompt.index("- Prioritize module 0."), prompt.index("- Prioritize module 299."))

    def test_speech_cli_and_original_modes(self):
        source = "Um, lock in on gameplay. No cap."
        result = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), "--mode", "speech"], input=source, encoding="utf-8", capture_output=True, check=True)
        self.assertIn("Prioritize gameplay", result.stdout)
        self.assertEqual(convert(source, "speech"), speech(source))
        self.assertTrue(convert(source).endswith(source))


    def test_ai_request_and_context(self):
        source = "Mega cook the cars. Actually, forget the cars. AI, you cooked there. We’re cooked on frame rates."
        response = {"choices": [{"message": {"content": "Repair frame rates; preserve the successful work."}, "finish_reason": "stop"}]}
        with patch("xqc.urlopen", return_value=io.BytesIO(json.dumps(response).encode())) as send:
            result = semantic_translate(source, endpoint="http://localhost:1234/v1/chat/completions", model="test-model", api_key="test-key", timeout=12)
        self.assertEqual(result, "Repair frame rates; preserve the successful work.")
        self.assertEqual(send.call_count, 1)
        request = send.call_args.args[0]
        body = json.loads(request.data)
        self.assertEqual(body["model"], "test-model")
        self.assertFalse(body["stream"])
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        self.assertEqual(send.call_args.kwargs["timeout"], 12)
        self.assertEqual(body["messages"][1]["content"].count(source), 1)
        self.assertIn("you cooked there", body["messages"][0]["content"])
        self.assertIn("bare 'cooked' is ambiguous", body["messages"][0]["content"])

    def test_ai_missing_configuration_and_empty_input(self):
        with patch("xqc.urlopen") as send:
            for source, endpoint, model in [("", "http://localhost", "m"), ("test", "", "m"), ("test", "http://localhost", ""), ("test", "file:///test", "m")]:
                with self.subTest(source=source, endpoint=endpoint, model=model), self.assertRaises(ValueError):
                    semantic_translate(source, endpoint=endpoint, model=model)
            send.assert_not_called()

    def test_ai_offline_modes_do_not_send(self):
        with patch("xqc.urlopen") as send:
            for mode in ("slang", "murmur", "distill", "speech"):
                self.assertTrue(convert("Lock in on gameplay.", mode))
            send.assert_not_called()

    def test_ai_reports_invalid_or_incomplete_response(self):
        for data in (b"not json", b"{}", b'{"choices": []}', b'{"choices": [{"message": {"content": null}}]}', b'{"choices": [{"message": {"content": "partial"}, "finish_reason": "length"}]}'):
            with self.subTest(data=data), patch("xqc.urlopen", return_value=io.BytesIO(data)), self.assertRaisesRegex(ValueError, "AI translation failed"):
                semantic_translate("test", endpoint="http://localhost", model="m")

    def test_ai_reports_connection_and_http_errors(self):
        for error in (URLError("offline"), TimeoutError(), HTTPError("http://localhost", 401, "Unauthorized", None, None)):
            with self.subTest(error=error), patch("xqc.urlopen", side_effect=error) as send, self.assertRaisesRegex(ValueError, "AI translation failed"):
                semantic_translate("test", endpoint="http://localhost", model="m")
            self.assertEqual(send.call_count, 1)

    def test_ai_cli_real_http_round_trip(self):
        received = []
        class Handler(BaseHTTPRequestHandler):
            def do_POST(self):
                received.append((self.path, self.headers.get("Authorization"), json.loads(self.rfile.read(int(self.headers["Content-Length"])))))
                data = json.dumps({"choices": [{"message": {"content": "Prioritize gameplay — preserve terrain."}, "finish_reason": "stop"}]}).encode()
                self.send_response(200)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            def log_message(self, *args):
                pass
        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                env = dict(os.environ, MURMUR_AI_ENDPOINT=f"http://127.0.0.1:{server.server_port}/v1/chat/completions", MURMUR_AI_MODEL="local-test", MURMUR_AI_API_KEY="test-token")
                source = "Um, lock in on gameplay. AI, you cooked on terrain."
                run = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), "--mode", "ai"], input=source, encoding="utf-8", capture_output=True, check=True, env=env, timeout=15)
                self.assertEqual(run.stdout.strip(), "Prioritize gameplay — preserve terrain.")
                self.assertEqual(len(received), 1)
                self.assertEqual(received[0][:2], ("/v1/chat/completions", "Bearer test-token"))
                self.assertIn(source, received[0][2]["messages"][1]["content"])
            finally:
                server.shutdown()
                thread.join()

    def test_ai_cli_missing_configuration(self):
        env = {k: v for k, v in os.environ.items() if k not in ("MURMUR_AI_ENDPOINT", "MURMUR_AI_MODEL", "MURMUR_AI_API_KEY")}
        run = subprocess.run([sys.executable, str(ROOT / "runtime/xqc.py"), "--mode", "ai", "--text", "Lock in."], encoding="utf-8", capture_output=True, env=env)
        self.assertEqual(run.returncode, 2)
        self.assertIn("requires --endpoint and --model", run.stderr)
        self.assertEqual(run.stdout, "")


if __name__ == "__main__":
    unittest.main()
