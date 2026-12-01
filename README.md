# Advent of Code

My Advent of Code workspace. One folder per language, one folder per year, a small CLI to do the boring parts, and a hand-built library (`python/aoclib`) for the reusable algorithms.

## Layout

```
aoc.toml               defaults (language)
.env                   AOC_SESSION=<cookie>  (gitignored)
tools/aoc.py           the CLI
tools/templates/<lang> scaffolding templates per language
data/<year>/dayNN/     input.txt + example.txt (gitignored)
python/aoclib/         my reusable library
python/<year>/dayNN/   solution.py + test_solution.py
python/<year>/README.md  per-year notes and progress
legacy/                old 2025 work, reference only
```

## Setup

1. Install [uv](https://docs.astral.sh/uv/).
2. Install the CLI once: `uv tool install --editable .` (gives you the `aoc` command anywhere inside the repo).
3. `cp .env.example .env` and paste your adventofcode.com `session` cookie value after `AOC_SESSION=`.

## Workflow

```
aoc new-year 2026       # create python/2026 + year README
aoc new-day             # today's day: scaffold + fetch input/example
aoc new-day 5 -y 2026   # a specific day
aoc fetch 5 --force     # refetch data (e.g. after unlocking part 2)
aoc run 5 --example     # run against example (-p 1|2 for one part)
aoc run 5               # run against real input
aoc readme 2026         # refresh the year progress table
uv run pytest                           # run all tests
```

Use `-l/--lang` before the command to pick another language (default in `aoc.toml`). Only Python templates exist so far; add `tools/templates/<lang>/` for others.

The example is the first code block on the puzzle page. Always check `example.txt` against the puzzle text; edit by hand if it's wrong. Answers are submitted manually on the site.

## Writing solutions

`solution.py` exposes `part1(data: str)` and `part2(data: str)`. Import from the library with `from aoclib.grid import ...`. Fill in `EXPECTED_PART1/2` in `test_solution.py` to turn on the example tests.

## Years

<!-- aoc:years:start -->

- [2026](python/2026/README.md) (Python)
- [2025](https://github.com/chris-steenkamp/aoc2025) (Python)
- [2024](https://github.com/chris-steenkamp/aoc2024) (Elixir)
- [2023](https://github.com/chris-steenkamp/aoc2023) (Java - SpringBoot)
- [2022](https://github.com/chris-steenkamp/aoc2022) (Python)
<!-- aoc:years:end -->
