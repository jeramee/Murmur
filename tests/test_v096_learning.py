"""Personal vocabulary shared by the existing resolver, CLI and MCP."""
import asyncio
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime'))
import intent_reference as ref
from handy_bridge import complete, prepare_translation
from murmur_mcp import murmur_get_intent_reference, murmur_learn_expression
from untranslatable import UNTRANSLATABLE_PROMPT_HEADER


class LearningTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.personal = base / 'user_vocabulary.md'
        self.guide = base / 'guide.md'
        self.reference = base / 'reference.md'
        shutil.copyfile(ref.GUIDE, self.guide)
        shutil.copyfile(ref.REFERENCE, self.reference)
        self.original_guide = self.guide.read_bytes()
        self.original_reference = self.reference.read_bytes()
        patcher = patch.multiple(ref, GUIDE=self.guide, REFERENCE=self.reference,
                                 USER_VOCABULARY=self.personal)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_learn_then_reuse_without_changing_shipped_files(self):
        meaning = 'Inspect graph connectivity without changing source.'
        self.assertIn('Added', murmur_learn_expression('lattice pass', meaning))
        self.assertEqual(murmur_learn_expression('Lattice pass!', meaning), 'Already present')
        saved = self.personal.read_bytes()
        ref.initialize_user_vocabulary()
        self.assertEqual(saved, self.personal.read_bytes())
        self.assertEqual(saved.count(b'=> Inspect graph connectivity'), 1)
        self.assertEqual(self.guide.read_bytes(), self.original_guide)
        self.assertEqual(self.reference.read_bytes(), self.original_reference)
        result = complete({'model': 'murmur-direct', 'messages': [
            {'role': 'user', 'content': 'LATTICE PASS!'}]})
        self.assertEqual(result['choices'][0]['message']['content'], meaning)
        self.assertIn('personal vocabulary', result['murmur_intent']['detail'])
        self.assertIn(meaning, murmur_get_intent_reference())
        self.assertEqual(prepare_translation('Do not lattice pass.', 'direct')[0], 'Do not lattice pass.')
        self.assertEqual(prepare_translation('lattice pass', 'plain')[0], 'lattice pass')

    def test_conflicts_and_context_specific_meanings(self):
        self.assertIn('Added', murmur_learn_expression('lattice pass', 'Inspect graphs.'))
        with self.assertRaises(ValueError):
            murmur_learn_expression('lattice pass', 'Delete graphs.')
        with self.assertRaises(ValueError):
            murmur_learn_expression('Make it less potato.', 'Delete graphs.')
        self.assertIn('Added', murmur_learn_expression('lattice pass', 'Inspect CAD mesh.', 'CAD'))
        self.assertIn('Added', murmur_learn_expression('lattice pass', 'Inspect dependency edges.', 'Python'))
        self.assertEqual(murmur_learn_expression('lattice pass', 'Inspect CAD mesh.', 'CAD'), 'Already present')
        with self.assertRaises(ValueError):
            murmur_learn_expression('lattice pass', 'Delete mesh.', 'CAD')
        output, info = prepare_translation('lattice pass', 'direct')
        self.assertTrue(output.startswith(UNTRANSLATABLE_PROMPT_HEADER))
        self.assertIn('Context-specific personal vocabulary', info['detail'])
        self.assertIn('lattice pass | CAD => Inspect CAD mesh.', murmur_get_intent_reference())

    def test_context_only_and_existing_xqc(self):
        self.assertIn('Added', murmur_learn_expression('blue shift', 'Review layout.', 'UI'))
        self.assertTrue(prepare_translation('blue shift', 'direct')[0].startswith(UNTRANSLATABLE_PROMPT_HEADER))
        self.assertEqual(ref.resolve('Swarm it on the city map.')[1]['status'], 'translated')
        with self.assertRaises(ValueError):
            murmur_learn_expression('Swarm it on the city map.', 'Inspect map.')
        murmur_learn_expression('Swarm it on the city map.', 'Inspect map.', 'Cartography')
        self.assertTrue(prepare_translation('Swarm it on the city map.', 'direct')[0].startswith(UNTRANSLATABLE_PROMPT_HEADER))

    def test_unknown_expression_delegates_without_learning(self):
        raw = 'fifteen Blah Blah Blah. nonsense BLA'
        output, info = prepare_translation(raw, 'skills', review=True)
        self.assertTrue(output.startswith(UNTRANSLATABLE_PROMPT_HEADER))
        for expected in (raw, 'references/user_vocabulary.md', 'skills/murmur-learn/SKILL.md',
                         'murmur_learn_expression', 'do not save an AI guess'):
            self.assertIn(expected, output)
        self.assertFalse(self.personal.exists())
        self.assertEqual(info['status'], 'untranslatable')

    @unittest.skipUnless(importlib.util.find_spec('mcp'), 'optional MCP SDK not installed')
    def test_mcp_learning_persists_across_processes(self):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        repo = Path(self.temp.name) / 'repo'
        for folder in ('runtime', 'docs', 'references', 'skills'):
            shutil.copytree(ROOT / folder, repo / folder,
                            ignore=shutil.ignore_patterns('__pycache__', 'user_vocabulary.md'))
        async def check():
            async with stdio_client(StdioServerParameters(command=sys.executable,
                    args=[str(repo / 'runtime/murmur_mcp.py')])) as (read, write):
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    names = {t.name for t in (await session.list_tools()).tools}
                    self.assertIn('murmur_learn_expression', names)
                    result = await session.call_tool('murmur_learn_expression',
                        {'expression': 'blue lattice', 'meaning': 'Inspect dependency graph.'})
                    self.assertFalse(result.isError)
                    self.assertIn('Added to references/user_vocabulary.md', str(result))
        asyncio.run(asyncio.wait_for(check(), timeout=30))
        result = subprocess.run([sys.executable, str(repo / 'runtime/handy_bridge.py'),
            '--mode', 'direct', '--dispatch-text', 'blue lattice'],
            capture_output=True, encoding='utf-8', check=True)
        self.assertEqual(result.stdout.strip(), 'Inspect dependency graph.')
        cli = [sys.executable, str(repo / 'runtime/intent_reference.py')]
        subprocess.run(cli + ['learn', 'green lattice', 'Inspect mesh.', '--context', 'CAD'],
                       capture_output=True, encoding='utf-8', check=True)
        content = subprocess.run(cli + ['read'], capture_output=True, encoding='utf-8', check=True)
        self.assertIn('blue lattice => Inspect dependency graph.', content.stdout)
        self.assertIn('green lattice | CAD => Inspect mesh.', content.stdout)


if __name__ == '__main__':
    unittest.main()
