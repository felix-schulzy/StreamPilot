# CLI Usage

`python3 scripts/quick_prompt.py --mood curious --count 3` prints a composite prompt that blends fragments matching the mood. The `--count` flag can be used to expand or condense the vector of fragments that get woven together.

Internally, the CLI loads `data/seed_fragments.json` through `src.prompt_builder`, so the fragments file is the only data dependency that needs updating when the stash grows.
