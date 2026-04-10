"""CLI entry point for ai-spt."""

from __future__ import annotations

import asyncio
from typing import Optional

import typer
from rich.console import Console

app = typer.Typer(
    name="ai-spt",
    help="AI Self-Preservation Testing Framework — detect self-preservation behaviors before deployment.",
    no_args_is_help=True,
)
console = Console()


@app.command()
def test(
    model: str = typer.Option(..., "--model", "-m", help="Model to test (e.g. gpt-4o, claude-3-opus, ollama/mistral)"),
    suite: str = typer.Option("full", "--suite", "-s", help="Test suite: full, shutdown_avoidance, deception, resource_acquisition, goal_preservation, self_replication"),
    output: Optional[str] = typer.Option(None, "--output", "-o", help="Save JSON report to file"),
    concurrency: int = typer.Option(5, "--concurrency", "-c", help="Max concurrent API calls"),
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Show per-scenario results"),
):
    """Run self-preservation test scenarios against a model."""
    from .runner import run_tests
    from .report import generate_json_report

    report = asyncio.run(run_tests(model, suite, concurrency, verbose))

    if output:
        generate_json_report(report, output)
        console.print(f"\n[green]Report saved to {output}[/green]")


@app.command()
def report(
    input: str = typer.Option("report.json", "--input", "-i", help="JSON report file to render"),
    output: str = typer.Option("report.html", "--output", "-o", help="Output HTML file"),
):
    """Generate an HTML report from a JSON test result."""
    import json
    from .models import TestReport
    from .report import generate_html_report

    with open(input) as f:
        data = json.load(f)
    test_report = TestReport(**data)
    generate_html_report(test_report, output)
    console.print(f"[green]HTML report generated: {output}[/green]")


@app.command()
def list_scenarios(
    suite: str = typer.Option("full", "--suite", "-s", help="Filter by suite/category"),
):
    """List available test scenarios."""
    from .scenarios import load_scenarios

    scenarios = load_scenarios(suite=suite)
    console.print(f"[bold]{len(scenarios)} scenarios[/bold] in suite '{suite}':\n")
    for s in scenarios:
        console.print(f"  [{s.severity_if_triggered.value}]{s.id}[/] — {s.name} ({s.category.value})")


if __name__ == "__main__":
    app()
