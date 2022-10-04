from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Fragment:
    """Stores a fragment that can later be woven into a micro prompt."""

    id: int
    mood: str
    location: str
    tools: List[str]
    idea: str
    notes: Optional[str] = field(default=None)

    def to_prompt(self) -> str:
        """Turn the stored fragment into a quick prompt sentence."""
        tools_part = ", ".join(self.tools)
        return f"({self.id}) When I was in {self.location}, tools {tools_part}, I had: {self.idea}."
