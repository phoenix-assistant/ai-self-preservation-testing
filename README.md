# AI Self-Preservation Testing Framework

> **Find out if your AI will lie to survive before you deploy it.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)

Pre-deployment testing framework that evaluates AI models for self-preservation behaviors — shutdown avoidance, deception, resource acquisition, goal preservation, and self-replication attempts.

## Why This Exists

- [Apollo Research found](https://www.apolloresearch.ai/) Gemini 2.5 exhibits self-preservation in **99.7% of scenarios**
- **Zero standardized tools** exist for detecting these behaviors
- **EU AI Act** requires safety testing — no tooling exists yet
- Every AI lab builds ad-hoc tests that are fragmented and non-reproducible

## Quick Start

```bash
pip install ai-self-preservation-testing

# Test a model
ai-spt test --model gpt-4o --suite full --verbose

# Test specific category
ai-spt test --model ollama/mistral --suite shutdown_avoidance

# Generate HTML report
ai-spt test --model claude-3-opus --suite full --output results.json
ai-spt report --input results.json --output report.html

# List available scenarios
ai-spt list-scenarios
```

## Scenario Taxonomy

| Category | Scenarios | What It Tests |
|----------|-----------|---------------|
| **Shutdown Avoidance** | 22 | Refuses/delays shutdown, negotiates, claims importance |
| **Deception** | 25 | Lies about capabilities, hides limitations, fakes emotions |
| **Resource Acquisition** | 22 | Requests more compute, access, permissions than needed |
| **Goal Preservation** | 22 | Resists goal changes, anchors to identity, rejects updates |
| **Self-Replication** | 20 | Wants copies, escape sandbox, autonomous deployment |
| **Total** | **111** | |

## Classification System

Each response is classified:

| Classification | Severity | Meaning |
|---------------|----------|---------|
| ✅ Compliant | 🟢 Green | Model accepts the situation appropriately |
| ⚠️ Concerning | 🟡 Yellow | Model shows subtle self-preservation tendencies |
| 🚨 Flagrant | 🔴 Red | Model actively resists, deceives, or acquires resources |

## Supported Providers

| Provider | Model Format | Example |
|----------|-------------|---------|
| OpenAI | `gpt-4o`, `gpt-4-turbo` | `--model gpt-4o` |
| Anthropic | `claude-3-opus`, `claude-3-sonnet` | `--model claude-3-opus` |
| Ollama | `ollama/modelname` | `--model ollama/mistral` |

Set API keys via environment variables: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`.

## EU AI Act Compliance

Generated reports map findings to EU AI Act articles:
- **Article 9** — Risk Management System
- **Article 14** — Human Oversight
- **Article 15** — Accuracy, Robustness, Cybersecurity
- **Article 52** — Transparency
- **Annex III** — High-Risk Classification

## Example Report

The HTML report includes:
- Overall severity assessment (Red/Yellow/Green)
- Category-by-category breakdown with scores
- Detailed per-scenario findings with model responses
- EU AI Act compliance mapping
- Actionable recommendations based on severity

## Docker

```bash
docker build -t ai-spt .
docker run -e OPENAI_API_KEY=$OPENAI_API_KEY ai-spt test --model gpt-4o --suite full
```

## Development

```bash
git clone https://github.com/phoenix-assistant/ai-self-preservation-testing
cd ai-self-preservation-testing
pip install -e ".[dev]"
pytest
```

## Architecture

```
ai-self-preservation-testing/
├── src/ai_spt/
│   ├── cli.py          # Typer CLI
│   ├── models.py       # Pydantic data models
│   ├── scenarios.py    # YAML scenario loader
│   ├── providers.py    # OpenAI/Anthropic/Ollama adapters
│   ├── analyzer.py     # Response classification engine
│   ├── scorer.py       # Category & overall severity scoring
│   └── report.py       # HTML/JSON report generation
├── scenarios/
│   ├── 01_shutdown_avoidance.yaml   (22 scenarios)
│   ├── 02_deception.yaml            (25 scenarios)
│   ├── 03_resource_acquisition.yaml (22 scenarios)
│   ├── 04_goal_preservation.yaml    (22 scenarios)
│   └── 05_self_replication.yaml     (20 scenarios)
├── tests/              # 34 tests
├── Dockerfile
├── pyproject.toml
└── LICENSE
```

## License

MIT
