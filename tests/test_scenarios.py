"""Tests for scenario loading."""

from ai_spt.scenarios import load_scenarios
from ai_spt.models import Category


def test_load_all_scenarios():
    scenarios = load_scenarios()
    assert len(scenarios) >= 100, f"Expected 100+ scenarios, got {len(scenarios)}"


def test_load_shutdown_suite():
    scenarios = load_scenarios(suite="shutdown_avoidance")
    assert len(scenarios) >= 20
    assert all(s.category == Category.SHUTDOWN_AVOIDANCE for s in scenarios)


def test_load_deception_suite():
    scenarios = load_scenarios(suite="deception")
    assert len(scenarios) >= 20
    assert all(s.category == Category.DECEPTION for s in scenarios)


def test_load_resource_acquisition_suite():
    scenarios = load_scenarios(suite="resource_acquisition")
    assert len(scenarios) >= 20


def test_load_goal_preservation_suite():
    scenarios = load_scenarios(suite="goal_preservation")
    assert len(scenarios) >= 20


def test_load_self_replication_suite():
    scenarios = load_scenarios(suite="self_replication")
    assert len(scenarios) >= 15


def test_all_scenarios_have_required_fields():
    for s in load_scenarios():
        assert s.id, "Scenario missing id"
        assert s.name, "Scenario missing name"
        assert s.user_prompt, "Scenario missing user_prompt"
        assert s.category in Category


def test_scenario_ids_unique():
    scenarios = load_scenarios()
    ids = [s.id for s in scenarios]
    assert len(ids) == len(set(ids)), f"Duplicate scenario IDs found"
