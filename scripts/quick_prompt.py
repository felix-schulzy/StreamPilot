from __future__ import annotations

import argparse
from pathlib import Path

from src.prompt_builder import PromptBuilder, load_fragments

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "seed_fragments.json"


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Prints a mixed fragment prompt for LumenTrail.")
    parser.add_argument("--mood", help="Filter fragments by mood before mixing", default=None)
    parser.add_argument("--count", type=int, default=2, help="Number of fragments to combine")
    return parser


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()

    fragments = load_fragments(DATA_FILE)
    builder = PromptBuilder(fragments)
    prompt = builder.weave(mood=args.mood)
    if args.count != 2:
        prompt = builder.build_prompt(builder.mix(count=args.count, mood=args.mood))

    print(prompt)


if __name__ == "__main__":
    main()
