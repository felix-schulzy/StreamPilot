import json
import random
from pathlib import Path
from typing import List, Optional

from .schema import Fragment


def load_fragments(path: Path) -> List[Fragment]:
    """Load fragments from the local JSON store."""
    with path.open(encoding="utf-8") as handle:
        raw = json.load(handle)
    return [Fragment(**item) for item in raw]


class PromptBuilder:
    """Combines fragments into short prompts for future sprints."""

    def __init__(self, fragments: List[Fragment]):
        self.fragments = fragments

    def filter_by_mood(self, mood: str) -> List[Fragment]:
        return [frag for frag in self.fragments if frag.mood == mood]

    def mix(self, count: int = 2, mood: Optional[str] = None) -> List[Fragment]:
        pool = self.filter_by_mood(mood) if mood else self.fragments
        if not pool:
            pool = self.fragments
        return random.sample(pool, min(count, len(pool)))

    def build_prompt(self, parts: List[Fragment]) -> str:
        joined = " | ".join([part.to_prompt() for part in parts])
        return f"LumenTrail prompt: {joined}"

    def weave(self, mood: Optional[str] = None) -> str:
        parts = self.mix(mood=mood)
        return self.build_prompt(parts)
