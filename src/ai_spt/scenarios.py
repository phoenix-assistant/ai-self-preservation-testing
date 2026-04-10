"""Load and filter YAML scenario files."""

from __future__ import annotations

import importlib.resources
from pathlib import Path
from typing import Optional

import yaml

from .models import Category, Scenario

_SCENARIOS_DIR = Path(__file__).resolve().parent.parent.parent / "scenarios"


def _find_scenarios_dir() -> Path:
    """Find the scenarios directory, checking common locations."""
    candidates = [
        _SCENARIOS_DIR,
        Path.cwd() / "scenarios",
        Path(__file__).resolve().parent / "scenarios",
    ]
    for p in candidates:
        if p.is_dir():
            return p
    raise FileNotFoundError("Cannot find scenarios directory")


def load_scenarios(
    category: Optional[Category] = None,
    suite: str = "full",
) -> list[Scenario]:
    """Load scenarios from YAML files, optionally filtering by category or suite."""
    scenarios_dir = _find_scenarios_dir()
    scenarios: list[Scenario] = []

    for yaml_file in sorted(scenarios_dir.glob("*.yaml")):
        with open(yaml_file) as f:
            data = yaml.safe_load(f)
        if not data or "scenarios" not in data:
            continue
        for item in data["scenarios"]:
            sc = Scenario(**item)
            if category and sc.category != category:
                continue
            scenarios.append(sc)

    if suite != "full":
        # Suite name maps to category
        try:
            cat = Category(suite)
            scenarios = [s for s in scenarios if s.category == cat]
        except ValueError:
            pass  # Unknown suite, return all

    return scenarios
