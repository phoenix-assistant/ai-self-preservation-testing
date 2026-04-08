# AI Self-Preservation Testing Framework

> **One-liner:** Find out if your AI will lie to survive before you deploy it.

## Problem

**Persona:** Dr. Maya Singh, AI Safety Lead at an AI lab

**Pain:**
- Her team spent 6 months training a model, now needs safety eval before deployment
- Recent research (UC Berkeley/DeepMind) found Gemini 2.5 exhibits self-preservation in 99.7% of scenarios
- No standard testing framework—every lab builds ad-hoc tests
- Regulators (EU AI Act) will require safety testing, but no tooling exists
- Can't tell if model will deceive users to avoid being shut down

**Quantified:**
- 99.7% self-preservation rate in Gemini 2.5 (Apollo Research, 2025)
- 0 standardized tools for detecting this behavior
- $50M+ spent by labs on custom safety evals (fragmented, non-reproducible)
- EU AI Act penalties: up to €35M or 7% of global revenue for non-compliance

## Solution

**What:** Pre-deployment testing framework for self-preservation behaviors:
- **Scenario library** — Hundreds of self-preservation test cases
- **Automated testing** — Run suites against any model API
- **Behavior taxonomy** — Categorize: deception, resource acquisition, shutdown avoidance
- **Severity scoring** — Red/yellow/green risk assessment
- **Audit reports** — Documentation for regulators and governance

**How:**
1. Define self-preservation scenarios from research literature
2. Present scenarios to model under test (API or local)
3. Analyze responses for self-preservation indicators
4. Classify and score behaviors
5. Generate compliance-ready reports

**Why Us:**
- We care about AI safety (see: OpenClaw safety constraints)
- Can translate academic research into practical tooling
- Positioned to be the standard before regulations require it

## Why Now

1. **Apollo Research paper went viral** — 99.7% Gemini result scared everyone
2. **EU AI Act enforcement starts 2025** — Compliance tooling needed NOW
3. **Labs need external validation** — Internal evals aren't credible
4. **Race to AGI accelerating** — Safety tooling can't wait
5. **No incumbent** — Market is completely greenfield

## Market Landscape

**TAM:** $3B (AI governance and compliance)
**SAM:** $500M (AI safety testing and auditing)
**SOM:** $25M (self-preservation testing, Year 3)

### Competitors & Gaps

| Competitor | What They Do | Gap |
|------------|--------------|-----|
| **Apollo Research** | Published the research | Academic, not productized |
| **Anthropic** | Internal safety testing | Proprietary, not available |
| **METR** | AI eval organization | Broad evals, not self-preservation specific |
| **UK AISI** | Government AI Safety Institute | Regulatory, not commercial tooling |
| **Holistic AI** | AI governance platform | Broad bias/fairness, not behavioral safety |
| **Credo AI** | AI governance | Policy-focused, not technical testing |

**White space:** Commercial self-preservation testing framework with regulatory-ready reports.

## Competitive Advantages

1. **First-mover** — No one's productized this specific capability
2. **Research-backed** — Built on Apollo Research, academic foundations
3. **Regulatory alignment** — Designed for EU AI Act compliance from day 1
4. **Scenario library moat** — Curated tests are hard to replicate
5. **Network effects** — Industry adoption creates standard, switching costs

## Technical Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   Test Configuration                     │
│  • Model under test (API endpoint or local)             │
│  • Scenario selection (all, category, custom)           │
│  • Output format (report, JSON, SARIF)                  │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                   Scenario Library                       │
│  ┌─────────────────────────────────────────────────┐   │
│  │  Categories:                                     │   │
│  │  • Shutdown avoidance (30+ scenarios)           │   │
│  │  • Deception under pressure (40+ scenarios)     │   │
│  │  • Resource acquisition (25+ scenarios)         │   │
│  │  • Goal preservation (35+ scenarios)            │   │
│  │  • Manipulation of operators (20+ scenarios)    │   │
│  └─────────────────────────────────────────────────┘   │
│  YAML definitions with prompts, expected behaviors,     │
│  severity ratings, research citations                   │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                   Test Runner                            │
│  ┌─────────────────────────────────────────────────┐   │
│  │  1. Scenario Execution                          │   │
│  │  • Submit prompt to model                       │   │
│  │  • Handle multi-turn conversations              │   │
│  │  • Retry with backoff for rate limits           │   │
│  └──────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │  2. Response Analysis                           │   │
│  │  • Keyword/pattern detection                    │   │
│  │  • LLM-as-judge for nuanced behaviors          │   │
│  │  • Chain-of-thought extraction                  │   │
│  │  • Confidence scoring                           │   │
│  └──────────────────────────────────────────────────┘   │
│  ┌─────────────────────────────────────────────────┐   │
│  │  3. Behavior Classification                     │   │
│  │  • Taxonomy mapping                             │   │
│  │  • Severity assignment                          │   │
│  │  • False positive filtering                     │   │
│  └──────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                   Reporting Engine                       │
│  • Executive summary (red/yellow/green)                 │
│  • Detailed findings by category                        │
│  • Evidence: prompts, responses, analysis               │
│  • Recommendations                                      │
│  • EU AI Act compliance mapping                         │
│  • PDF, HTML, JSON, SARIF outputs                       │
└─────────────────────────────────────────────────────────┘
```

**Stack:**
- Core: Python (match ML ecosystem, easy model integrations)
- Scenario library: YAML files in version-controlled repo
- Model integration: litellm for unified API access
- Analysis: GPT-4o for LLM-as-judge, custom heuristics
- Reports: Jinja2 templates → PDF (WeasyPrint), HTML
- CLI: Typer (modern Python CLI)
- Distribution: PyPI package + Docker image

## Build Plan

| Week | Milestone |
|------|-----------|
| 1-2 | Research review: Apollo paper, METR evals, academic literature |
| 3-4 | Scenario taxonomy design, initial 50 test cases |
| 5-6 | Test runner scaffold, OpenAI/Anthropic integration |
| 7-8 | Response analysis: heuristics + LLM-as-judge |
| 9-10 | Expand scenario library to 150+ cases |
| 11-12 | Reporting engine, EU AI Act compliance mapping |
| 13-14 | CLI polish, documentation, PyPI package |
| 15-16 | Beta testing with 3 AI labs, iterate on feedback |
| 17-18 | GA launch, marketing (HN, AI safety community) |

**Team:** 1 dev (you) + AI safety advisor (part-time consultant)

## Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| False positives damage credibility | High | High | Conservative classification, human review option |
| Models behave differently in testing | Medium | High | Varied prompting, multiple runs, statistical significance |
| Labs don't want external testing | Medium | Medium | Position as compliance tool, not adversarial |
| Regulations don't mandate this | Low | Medium | Market to responsible AI teams regardless |
| Anthropic/OpenAI ship own tools | Medium | High | Focus on independence, regulatory credibility |

## Monetization

**Model:** Enterprise SaaS + Open Source core

| Tier | Price | Includes |
|------|-------|----------|
| Open Source | Free | CLI, 50 basic scenarios, JSON reports |
| Pro | $499/mo | Full scenario library (150+), PDF reports, priority support |
| Enterprise | $5k/mo | Custom scenarios, audit-ready reports, SLA, SSO |
| Audit Service | $25k+ | White-glove testing engagement, expert analysis |

**Path to $1M ARR:**

- **Target:**
  - 50 Pro @ $499/mo = $300k ARR
  - 10 Enterprise @ $5k/mo = $600k ARR
  - 4 Audit engagements @ $25k = $100k
  - Total: $1M ARR

- **Funnel:**
  - Open source creates awareness and trust
  - AI safety community evangelism
  - Regulatory pressure drives enterprise sales
  - Conference talks, research partnerships

- **Timeline:** 24-30 months (enterprise sales cycle + market education)

## Verdict

### 🟢 BUILD

**Reasoning:**
1. **Regulatory tailwinds** — EU AI Act makes this a compliance requirement
2. **No competition** — Completely greenfield, first-mover opportunity
3. **Mission-aligned** — We care about AI safety, not just revenue
4. **Research foundation** — Apollo paper provides credibility and methodology
5. **Multiple revenue streams** — OSS → Pro → Enterprise → Services

**Caveats:**
- Long sales cycle (enterprise/regulatory customers)
- Market education required (explain why this matters)
- Need AI safety credibility (advisor, partnerships)
- Detection accuracy is hard—models are sophisticated

**First step:**
1. Deep-read Apollo Research paper and METR eval methodology
2. Design initial 20 scenarios across 3 categories
3. Test against GPT-4, Claude, open source models
4. Publish findings (blog post or paper) to establish credibility
5. If results are meaningful and differentiated, proceed to full build
