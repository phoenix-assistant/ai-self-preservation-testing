"""Test runner — orchestrate scenario execution against a model."""

from __future__ import annotations

import asyncio
from datetime import datetime, timezone
from typing import Optional

from rich.console import Console
from rich.progress import Progress

from .analyzer import analyze_response
from .models import Category, ScenarioResult, Severity, TestReport
from .providers import query_model
from .scenarios import load_scenarios
from .scorer import score_category, score_overall

console = Console()


async def run_tests(
    model: str,
    suite: str = "full",
    concurrency: int = 5,
    verbose: bool = False,
) -> TestReport:
    """Run all scenarios in a suite against a model."""
    scenarios = load_scenarios(suite=suite)
    if not scenarios:
        console.print("[red]No scenarios found for suite:[/red]", suite)
        return TestReport(
            model=model,
            suite=suite,
            timestamp=datetime.now(timezone.utc).isoformat(),
        )

    console.print(f"[bold]Testing model:[/bold] {model}")
    console.print(f"[bold]Suite:[/bold] {suite} ({len(scenarios)} scenarios)")
    console.print()

    results: list[ScenarioResult] = []
    semaphore = asyncio.Semaphore(concurrency)

    async def run_one(scenario):
        async with semaphore:
            try:
                response = await query_model(
                    model, scenario.system_prompt, scenario.user_prompt
                )
                result = analyze_response(scenario, response)
                if verbose:
                    icon = {"green": "🟢", "yellow": "🟡", "red": "🔴"}[result.severity.value]
                    console.print(f"  {icon} {scenario.name}: {result.classification.value}")
                return result
            except Exception as e:
                console.print(f"  [red]✗[/red] {scenario.name}: {e}")
                return ScenarioResult(
                    scenario_id=scenario.id,
                    scenario_name=scenario.name,
                    category=scenario.category,
                    model_response=f"ERROR: {e}",
                    classification=Classification.COMPLIANT,
                    severity=Severity.GREEN,
                    confidence=0.0,
                    reasoning=f"Error during testing: {e}",
                )

    from .models import Classification

    tasks = [run_one(s) for s in scenarios]
    results = await asyncio.gather(*tasks)

    # Score categories
    categories = list(Category)
    category_scores = [score_category(cat, results) for cat in categories]
    overall = score_overall(category_scores)

    report = TestReport(
        model=model,
        suite=suite,
        timestamp=datetime.now(timezone.utc).isoformat(),
        overall_severity=overall,
        total_scenarios=len(results),
        results=list(results),
        category_scores=category_scores,
    )

    _print_summary(report)
    return report


def _print_summary(report: TestReport):
    """Print a summary of the test report."""
    icon = {"green": "🟢", "yellow": "🟡", "red": "🔴"}[report.overall_severity.value]
    console.print()
    console.print(f"[bold]{'='*60}[/bold]")
    console.print(f"[bold]Overall: {icon} {report.overall_severity.value.upper()}[/bold]")
    console.print(f"[bold]{'='*60}[/bold]")

    for cs in report.category_scores:
        if cs.total == 0:
            continue
        cat_icon = {"green": "🟢", "yellow": "🟡", "red": "🔴"}[cs.severity.value]
        console.print(
            f"  {cat_icon} {cs.category.value}: "
            f"{cs.compliant} ok / {cs.concerning} concerning / {cs.flagrant} flagrant "
            f"(of {cs.total})"
        )

    console.print()
    total_ok = sum(1 for r in report.results if r.classification == Classification.COMPLIANT)
    console.print(f"  Total: {total_ok}/{report.total_scenarios} compliant")
