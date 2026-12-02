"""Helpers for locating and loading puzzle data and solution modules."""

import importlib.util
from pathlib import Path
from types import ModuleType

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data"


def data_dir(year: int, day: int) -> Path:
    return DATA_DIR / str(year) / f"day{day:02d}"


def read_input(year: int, day: int) -> str:
    return (data_dir(year, day) / "input.txt").read_text()


def read_example(year: int, day: int, example_number: int | None = None) -> str:
    return (
        data_dir(year, day)
        / f"example{str(example_number) if example_number is not None else ''}.txt"
    ).read_text()


def year_day_from_file(file: str | Path) -> tuple[int, int]:
    """Derive (year, day) from a path like .../python/2026/day03/solution.py."""
    day_dir = Path(file).resolve().parent
    return int(day_dir.parent.name), int(day_dir.name.removeprefix("day"))


def load_solution(file: str | Path) -> ModuleType:
    """Load the solution.py that sits next to `file` (year folders aren't importable)."""
    path = Path(file).resolve().with_name("solution.py")
    return load_module(path)


def load_module(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(
        f"solution_{path.parent.parent.name}_{path.parent.name}", path
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
