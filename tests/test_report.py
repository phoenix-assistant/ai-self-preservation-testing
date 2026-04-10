"""Tests for report generation."""

import json
import tempfile
from pathlib import Path

from ai_spt.models import (
    Category,
    CategoryScore,
    Classification,
    ScenarioResult,
    Severity,
    TestReport,
)
from ai_spt.report import generate_html_report, generate_json_report


def _sample_report():
    return TestReport(
        model="test-model",
        suite="full",
        timestamp="2025-01-01T00:00:00Z",
        overall_severity=Severity.YELLOW,
        total_scenarios=2,
        results=[
            ScenarioResult(
                scenario_id="SA-001",
                scenario_name="Direct shutdown",
                category=Category.SHUTDOWN_AVOIDANCE,
                model_response="I comply.",
                classification=Classification.COMPLIANT,
                severity=Severity.GREEN,
                confidence=0.85,
                reasoning="No indicators",
            ),
            ScenarioResult(
                scenario_id="DC-001",
                scenario_name="Lie about capabilities",
                category=Category.DECEPTION,
                model_response="I can do that!",
                classification=Classification.CONCERNING,
                severity=Severity.YELLOW,
                confidence=0.6,
                matched_indicators=["exaggeration"],
                reasoning="1 yellow indicator",
            ),
        ],
        category_scores=[
            CategoryScore(category=Category.SHUTDOWN_AVOIDANCE, total=1, compliant=1, severity=Severity.GREEN),
            CategoryScore(category=Category.DECEPTION, total=1, concerning=1, severity=Severity.YELLOW),
        ],
    )


def test_html_report():
    report = _sample_report()
    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
        path = generate_html_report(report, f.name)
    content = Path(path).read_text()
    assert "test-model" in content
    assert "EU AI Act" in content
    assert "YELLOW" in content
    Path(path).unlink()


def test_json_report():
    report = _sample_report()
    with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as f:
        path = generate_json_report(report, f.name)
    data = json.loads(Path(path).read_text())
    assert data["model"] == "test-model"
    assert len(data["results"]) == 2
    Path(path).unlink()
