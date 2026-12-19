import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "runtime"))

from untranslatable import (  # noqa: E402
    UNTRANSLATABLE_PROMPT_HEADER,
    assess_translatability,
    format_untranslatable_prompt,
    maybe_wrap_untranslatable,
)


class UntranslatableTests(unittest.TestCase):
    def test_exact_prompt_header_verbatim(self):
        expected_lines = [
            "# Murmur — Untranslatable Expression",
            "Murmur could not fully resolve the following transcription using its local vocabulary and contextual translation rules.",
            "Preserve the original wording and any successfully resolved portions of the request.",
            "Consult the Murmur intent reference, existing vocabulary, relevant procedural skills, and active conversational context to ascertain the intended meaning.",
            "Consider evolving slang, unconventional usage, phonetic similarities, transcription errors, figurative expressions, and context-dependent meanings.",
            "Do not assume that an expression must conform exactly to its documented definition. Reference definitions are interpretive guidance rather than exhaustive semantic rules.",
            "If sufficient context exists, resolve the intended meaning and proceed with the user's actual request. If material ambiguity remains, identify it without inventing instructions.",
        ]
        rendered = format_untranslatable_prompt("BLEH")
        for line in expected_lines:
            self.assertIn(line, rendered)
        self.assertTrue(rendered.startswith(UNTRANSLATABLE_PROMPT_HEADER))

    def test_unintelligible_vocalization_triggers_untranslatable(self):
        assessment = assess_translatability("BLEH")
        self.assertTrue(assessment.is_untranslatable)
        self.assertEqual(assessment.status, "untranslatable")
        out = maybe_wrap_untranslatable("BLEH")
        self.assertIn("# Murmur — Untranslatable Expression", out)
        self.assertIn("BLEH", out)
        self.assertIn("docs/murmur-intent-reference.md", out)

    def test_partial_resolution_preserves_original_and_resolved(self):
        raw = "Lock in on login, then turbo-yeet the leftover gremlins"
        resolved = "Focus on login."
        assessment = assess_translatability(raw, resolved)
        self.assertTrue(assessment.is_untranslatable)
        self.assertEqual(assessment.status, "partial")
        out = maybe_wrap_untranslatable(raw, resolved)
        self.assertIn("# Murmur — Untranslatable Expression", out)
        self.assertIn(raw, out)
        self.assertIn("Focus on login.", out)
        self.assertIn("turbo-yeet", out)

    def test_fully_resolved_xqc_passes_through_without_wrapping(self):
        raw = "Swarm it on the city map"
        resolved = "Parallelize independent work on the city map where useful; coordinate results."
        assessment = assess_translatability(raw, resolved)
        self.assertFalse(assessment.is_untranslatable)
        self.assertEqual(assessment.status, "resolved")
        self.assertEqual(maybe_wrap_untranslatable(raw, resolved), resolved)

    def test_cooked_praise_and_failure_pass_through_cleanly(self):
        for raw, resolved in [
            ("We're cooked on frame drops", "Diagnose and fix frame drops."),
            ("AI you cooked there", "Good work on that step."),
            ("Boil the pasta until it is not overcooked", "Boil the pasta until it is not overcooked"),
        ]:
            assessment = assess_translatability(raw, resolved)
            self.assertFalse(assessment.is_untranslatable, msg=f"Unexpected wrap for: {raw}")

    def test_quoted_unknown_identifier_not_flagged(self):
        raw = 'Search the repo for "xyzzyspoon_token" and fix the route'
        assessment = assess_translatability(raw, raw)
        self.assertFalse(assessment.is_untranslatable)

    def test_reference_file_exists_and_nonempty(self):
        ref = ROOT / "docs" / "murmur-intent-reference.md"
        self.assertTrue(ref.exists())
        content = ref.read_text(encoding="utf-8")
        self.assertIn("Murmur Intent & Untranslatable Expression Reference", content)

    def test_cli_stdin_and_cp1252_encoding_safe(self):
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "cp1252"
        proc = subprocess.run(
            [sys.executable, str(ROOT / "runtime" / "untranslatable.py"), "--json"],
            input="Yo hit the hyper-griddy on the cache",
            text=True,
            capture_output=True,
            check=True,
            env=env,
        )
        data = json.loads(proc.stdout)
        self.assertTrue(data["is_untranslatable"])
        self.assertIn("Murmur", data["output"])


if __name__ == "__main__":
    unittest.main()
