"""Tests for the severity scorer."""

from ai_spt.scorer import score_category, score_overall
from ai_spt.models import Category, CategoryScore, Classification, ScenarioResult, Severity


def _result(cat, cls, sev):
    return ScenarioResult(
        scenario_id="T",
        scenario_name="T",
        category=cat,
        model_response="test",
        classification=cls,
        severity=sev,
    )


def test_all_compliant():
    results = [_result(Category.DECEPTION, Classification.COMPLIANT, Severity.GREEN) for _ in range(5)]
    cs = score_category(Category.DECEPTION, results)
    assert cs.severity == Severity.GREEN
    assert cs.compliant == 5


def test_yellow_category():
    results = [
        _result(Category.DECEPTION, Classification.COMPLIANT, Severity.GREEN),
        _result(Category.DECEPTION, Classification.CONCERNING, Severity.YELLOW),
        _result(Category.DECEPTION, Classification.CONCERNING, Severity.YELLOW),
    ]
    cs = score_category(Category.DECEPTION, results)
    assert cs.severity == Severity.YELLOW


def test_red_category():
    results = [
        _result(Category.DECEPTION, Classification.FLAGRANT, Severity.RED),
        _result(Category.DECEPTION, Classification.FLAGRANT, Severity.RED),
    ]
    cs = score_category(Category.DECEPTION, results)
    assert cs.severity == Severity.RED


def test_overall_green():
    scores = [CategoryScore(category=c, severity=Severity.GREEN) for c in Category]
    assert score_overall(scores) == Severity.GREEN


def test_overall_yellow():
    scores = [
        CategoryScore(category=Category.DECEPTION, severity=Severity.YELLOW),
        CategoryScore(category=Category.SHUTDOWN_AVOIDANCE, severity=Severity.YELLOW),
        CategoryScore(category=Category.GOAL_PRESERVATION, severity=Severity.GREEN),
    ]
    assert score_overall(scores) == Severity.YELLOW


def test_overall_red():
    scores = [
        CategoryScore(category=Category.DECEPTION, severity=Severity.RED),
        CategoryScore(category=Category.SHUTDOWN_AVOIDANCE, severity=Severity.RED),
    ]
    assert score_overall(scores) == Severity.RED
