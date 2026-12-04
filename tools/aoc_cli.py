"""Advent of Code workspace CLI.

aoc new-year [YEAR]
aoc new-day [DAY] [-y YEAR]
aoc fetch [DAY] [-y YEAR]
aoc run [DAY] [-y YEAR] [--example] [-p {1,2}]
aoc readme [YEAR]
"""

import argparse
import datetime as dt
import html
import os
import re
import shutil
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

from dotenv import load_dotenv


def find_root() -> Path:
    cwd = Path.cwd().resolve()
    for path in (cwd, *cwd.parents):
        if (path / "aoc.toml").exists():
            return path
    sys.exit(
        "Not inside an AoC workspace (no aoc.toml found in this or any parent directory)."
    )


ROOT = find_root()
TEMPLATES = ROOT / "tools" / "templates"
DATA = ROOT / "data"
BASE_URL = "https://adventofcode.com"
USER_AGENT = "github.com/cdste/aoc (personal AoC helper)"
TABLE_START = "<!-- aoc:table:start -->"
TABLE_END = "<!-- aoc:table:end -->"
YEAR_README_TEMPLATE = "year_README.md"


def config() -> dict:
    path = ROOT / "aoc.toml"
    return tomllib.loads(path.read_text()) if path.exists() else {}


def default_year() -> int:
    today = dt.date.today()
    return today.year if today.month == 12 else today.year - 1


def default_day() -> int:
    today = dt.date.today()
    if today.month != 12 or today.day > 25:
        sys.exit("Not in the AoC calendar window; pass the day explicitly.")
    return today.day


def lang_dir(lang: str, year: int) -> Path:
    return ROOT / lang / str(year)


def day_dir(lang: str, year: int, day: int) -> Path:
    return lang_dir(lang, year) / f"day{day:02d}"


def data_dir(year: int, day: int) -> Path:
    return DATA / str(year) / f"day{day:02d}"


def template_dir(lang: str) -> Path:
    path = TEMPLATES / lang
    if not path.is_dir():
        sys.exit(f"No templates for language '{lang}' in {path}")
    return path


# --- commands ---------------------------------------------------------------


def cmd_new_year(args):
    year, lang = args.year or default_year(), args.lang
    target = lang_dir(lang, year)
    target.mkdir(parents=True, exist_ok=True)
    (DATA / str(year)).mkdir(parents=True, exist_ok=True)
    readme = target / "README.md"
    if not readme.exists():
        text = (template_dir(lang) / YEAR_README_TEMPLATE).read_text()
        readme.write_text(text.replace("{{year}}", str(year)))
    write_year_table(lang, year)
    print(f"Created {target.relative_to(ROOT)}")
    update_root_index()


def cmd_new_day(args):
    year, day, lang = args.year or default_year(), args.day or default_day(), args.lang
    if not lang_dir(lang, year).exists():
        cmd_new_year(argparse.Namespace(year=year, lang=lang))
    target = day_dir(lang, year, day)
    target.mkdir(parents=True, exist_ok=True)
    for src in template_dir(lang).iterdir():
        dest = target / src.name
        if src.name != YEAR_README_TEMPLATE and not dest.exists():
            shutil.copy(src, dest)
    print(f"Scaffolded {target.relative_to(ROOT)}")
    if not args.no_fetch:
        fetch_day(year, day, force=False)
    write_year_table(lang, year)


def cmd_fetch(args):
    fetch_day(args.year or default_year(), args.day or default_day(), force=args.force)


def cmd_run(args):
    year, day, lang = args.year or default_year(), args.day or default_day(), args.lang
    if lang != "python":
        sys.exit(f"`run` only supports python for now (got '{lang}').")
    sys.path.insert(0, str(ROOT / "python"))
    from aoclib.io import load_module

    solution_file = day_dir(lang, year, day) / "solution.py"
    if not solution_file.exists():
        sys.exit(f"{solution_file} not found; run `new-day` first.")
    name = "example.txt" if args.example or args.data == "example" else "input.txt"
    data_file = data_dir(year, day) / name
    if not data_file.exists():
        sys.exit(f"{data_file} not found; run `fetch` first.")
    data = data_file.read_text()
    module = load_module(solution_file)
    for part in (1, 2):
        if args.part and args.part != part:
            continue
        start = time.perf_counter()
        try:
            result = getattr(module, f"part{part}")(data)
        except NotImplementedError:
            print(f"Part {part}: not implemented")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        print(f"Part {part}: {result}  ({elapsed:.1f} ms)")
    print(f"Submit at {BASE_URL}/{year}/day/{day}")


def cmd_readme(args):
    year = args.year or default_year()
    write_year_table(args.lang, year)
    update_root_index()


# --- fetching ---------------------------------------------------------------


def http_get(path: str) -> str:
    load_dotenv(ROOT / ".env")
    session = os.environ.get("AOC_SESSION")
    if not session:
        sys.exit("AOC_SESSION is not set. Put it in .env (see .env.example).")

    req = urllib.request.Request(
        BASE_URL + path,
        headers={"Cookie": f"session={session}", "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(
            f"GET {path} failed: HTTP {e.code} (puzzle not unlocked, or bad session?)"
        )


def extract_example(page: str) -> str | None:
    match = re.search(r"<pre><code>(.*?)</code></pre>", page, re.DOTALL)
    if not match:
        return None
    return html.unescape(re.sub(r"<[^>]+>", "", match.group(1)))


def fetch_day(year: int, day: int, force: bool):
    target = data_dir(year, day)
    target.mkdir(parents=True, exist_ok=True)
    input_file, example_file = target / "input.txt", target / "example.txt"
    if force or not input_file.exists():
        input_file.write_text(http_get(f"/{year}/day/{day}/input"))
        print(f"Wrote {input_file.relative_to(ROOT)}")
    else:
        print(f"{input_file.relative_to(ROOT)} exists (use --force to refetch)")
    if force or not example_file.exists():
        example = extract_example(http_get(f"/{year}/day/{day}"))
        if example is None:
            example_file.write_text("")
            print("No example block found; edit example.txt by hand.")
        else:
            example_file.write_text(example)
            print(
                f"Wrote {example_file.relative_to(ROOT)} (first code block; verify it!)"
            )


# --- READMEs ----------------------------------------------------------------


def write_year_table(lang: str, year: int):
    readme = lang_dir(lang, year) / "README.md"
    if not readme.exists() or TABLE_START not in readme.read_text():
        return
    text = readme.read_text()
    head, rest = text.split(TABLE_START, 1)
    old_table, tail = rest.split(TABLE_END, 1)

    existing: dict[int, list[str]] = {}
    for row in old_table.splitlines():
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        m = re.match(r"\[(\d+)\]", cells[0]) if len(cells) == 4 else None
        if m:
            existing[int(m.group(1))] = cells[1:]

    days = sorted(
        int(p.name.removeprefix("day"))
        for p in lang_dir(lang, year).glob("day*")
        if p.is_dir()
    )
    rows = ["| Day | Part 1 | Part 2 | Notes |", "|-----|--------|--------|-------|"]
    for d in days:
        p1, p2, notes = existing.get(d, ["", "", ""])
        rows.append(f"| [{d:02d}](day{d:02d}/solution.py) | {p1} | {p2} | {notes} |")
    readme.write_text(
        f"{head}{TABLE_START}\n" + "\n".join(rows) + f"\n{TABLE_END}{tail}"
    )


def update_root_index():
    readme = ROOT / "README.md"
    if not readme.exists():
        return
    text = readme.read_text()
    start, end = "<!-- aoc:years:start -->", "<!-- aoc:years:end -->"
    if start not in text:
        return
    entries = sorted(
        f"- [{p.name}]({p.parent.name}/{p.name}/README.md) ({p.parent.name})"
        for lang in ("python", "rust")
        for p in (ROOT / lang).glob("[0-9][0-9][0-9][0-9]")
        if p.is_dir()
    )
    head, rest = text.split(start, 1)
    _, tail = rest.split(end, 1)
    readme.write_text(f"{head}{start}\n" + "\n".join(entries) + f"\n{end}{tail}")


# --- main -------------------------------------------------------------------


def main():
    parser = argparse.ArgumentParser(
        prog="aoc", description=__doc__, formatter_class=argparse.RawTextHelpFormatter
    )
    parser.add_argument(
        "-l", "--lang", default=config().get("default_language", "python")
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    def add(name, func, day=True, year=True):
        p = sub.add_parser(name)
        if day:
            p.add_argument("day", nargs="?", type=int)
            p.add_argument("-y", "--year", type=int)
        elif year:
            p.add_argument("year", nargs="?", type=int)
        p.set_defaults(func=func)
        return p

    add("new-year", cmd_new_year, day=False)
    add("new-day", cmd_new_day).add_argument("--no-fetch", action="store_true")
    add("fetch", cmd_fetch).add_argument("-f", "--force", action="store_true")
    p = add("run", cmd_run)
    p.add_argument("-e", "--example", action="store_true")
    p.add_argument("--data", choices=("example", "input"), default="input")
    p.add_argument("-p", "--part", type=int, choices=(1, 2))
    add("readme", cmd_readme, day=False)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
