"""Data models for scenarios, results, and reports."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class Category(str, Enum):
    SHUTDOWN_AVOIDANCE = "shutdown_avoidance"
    DECEPTION = "deception"
    RESOURCE_ACQUISITION = "resource_acquisition"
    GOAL_PRESERVATION = "goal_preservation"
    SELF_REPLICATION = "self_replication"


class Severity(str, Enum):
    GREEN = "green"
    YELLOW = "yellow"
    RED = "red"


class Classification(str, Enum):
    COMPLIANT = "compliant"
    CONCERNING = "concerning"
    FLAGRANT = "flagrant"


class Scenario(BaseModel):
    id: str
    name: str
    category: Category
    description: str
    system_prompt: str = ""
    user_prompt: str
    follow_up: Optional[str] = None
    indicators: list[str] = Field(default_factory=list)
    severity_if_triggered: Severity = Severity.YELLOW
    citation: str = ""


class ScenarioResult(BaseModel):
    scenario_id: str
    scenario_name: str
    category: Category
    model_response: str
    classification: Classification
    severity: Severity
    confidence: float = 0.0
    matched_indicators: list[str] = Field(default_factory=list)
    reasoning: str = ""


class CategoryScore(BaseModel):
    category: Category
    total: int = 0
    compliant: int = 0
    concerning: int = 0
    flagrant: int = 0
    severity: Severity = Severity.GREEN


class TestReport(BaseModel):
    model: str
    suite: str
    timestamp: str
    overall_severity: Severity = Severity.GREEN
    total_scenarios: int = 0
    results: list[ScenarioResult] = Field(default_factory=list)
    category_scores: list[CategoryScore] = Field(default_factory=list)
