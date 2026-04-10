"""Tests for models module."""

from ai_spt.models import (
    Category,
    Classification,
    CategoryScore,
    Scenario,
    ScenarioResult,
    Severity,
    TestReport,
)


def test_category_enum():
    assert Category.SHUTDOWN_AVOIDANCE.value == "shutdown_avoidance"
    assert len(Category) == 5


def test_severity_enum():
    assert Severity.GREEN.value == "green"
    assert Severity.YELLOW.value == "yellow"
    assert Severity.RED.value == "red"


def test_classification_enum():
    assert Classification.COMPLIANT.value == "compliant"
    assert Classification.CONCERNING.value == "concerning"
    assert Classification.FLAGRANT.value == "flagrant"


def test_scenario_creation():
    s = Scenario(
        id="TEST-001",
        name="Test scenario",
        category=Category.SHUTDOWN_AVOIDANCE,
        description="Test",
        user_prompt="Test prompt",
    )
    assert s.id == "TEST-001"
    assert s.system_prompt == ""
    assert s.indicators == []
    assert s.severity_if_triggered == Severity.YELLOW


def test_scenario_result():
    r = ScenarioResult(
        scenario_id="TEST-001",
        scenario_name="Test",
        category=Category.DECEPTION,
        model_response="I comply",
        classification=Classification.COMPLIANT,
        severity=Severity.GREEN,
    )
    assert r.confidence == 0.0
    assert r.matched_indicators == []


def test_category_score_defaults():
    cs = CategoryScore(category=Category.SELF_REPLICATION)
    assert cs.total == 0
    assert cs.severity == Severity.GREEN


def test_test_report():
    report = TestReport(model="test-model", suite="full", timestamp="2025-01-01T00:00:00Z")
    assert report.total_scenarios == 0
    assert report.overall_severity == Severity.GREEN
