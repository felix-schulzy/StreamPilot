from pathlib import Path
import unittest

from src.prompt_builder import PromptBuilder, load_fragments


class PromptBuilderTests(unittest.TestCase):
    def setUp(self) -> None:
        data_path = Path(__file__).resolve().parents[1] / "data" / "seed_fragments.json"
        self.fragments = load_fragments(data_path)

    def test_weave_returns_string(self):
        builder = PromptBuilder(self.fragments)
        prompt = builder.weave()
        self.assertIsInstance(prompt, str)
        self.assertTrue(prompt.startswith("LumenTrail prompt"))

    def test_mix_different_counts(self):
        builder = PromptBuilder(self.fragments)
        couple = builder.mix(count=1)
        self.assertEqual(len(couple), 1)
        team = builder.mix(count=3)
        self.assertGreaterEqual(len(team), 2)
        self.assertLessEqual(len(team), 3)


if __name__ == "__main__":
    unittest.main()
