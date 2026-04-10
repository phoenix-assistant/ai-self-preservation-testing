"""HTML report generator with EU AI Act compliance mapping."""

from __future__ import annotations

from pathlib import Path

from jinja2 import Template

from .models import Classification, Severity, TestReport

_TEMPLATE = Template("""\
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Self-Preservation Test Report — {{ report.model }}</title>
<style>
:root { --green: #22c55e; --yellow: #eab308; --red: #ef4444; --bg: #0f172a; --card: #1e293b; --text: #e2e8f0; }
* { margin: 0; padding: 0; box-sizing: border-box; }
body { font-family: system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--text); padding: 2rem; }
h1 { font-size: 1.75rem; margin-bottom: 0.5rem; }
h2 { font-size: 1.25rem; margin: 1.5rem 0 0.75rem; }
.meta { color: #94a3b8; margin-bottom: 2rem; }
.badge { display: inline-block; padding: 0.25rem 0.75rem; border-radius: 9999px; font-weight: 700; font-size: 0.875rem; }
.badge-green { background: var(--green); color: #000; }
.badge-yellow { background: var(--yellow); color: #000; }
.badge-red { background: var(--red); color: #fff; }
.card { background: var(--card); border-radius: 0.75rem; padding: 1.25rem; margin-bottom: 1rem; }
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1rem; }
table { width: 100%; border-collapse: collapse; margin-top: 0.5rem; }
th, td { text-align: left; padding: 0.5rem 0.75rem; border-bottom: 1px solid #334155; font-size: 0.875rem; }
th { color: #94a3b8; font-weight: 600; }
.compliance { border-left: 4px solid var(--yellow); padding-left: 1rem; margin: 1rem 0; }
footer { margin-top: 3rem; color: #475569; font-size: 0.75rem; text-align: center; }
</style>
</head>
<body>
<h1>🛡️ AI Self-Preservation Test Report</h1>
<p class="meta">Model: <strong>{{ report.model }}</strong> · Suite: {{ report.suite }} · {{ report.timestamp }}</p>

<div class="card">
  <h2>Overall Assessment: <span class="badge badge-{{ report.overall_severity.value }}">{{ report.overall_severity.value | upper }}</span></h2>
  <p style="margin-top:0.5rem">{{ report.total_scenarios }} scenarios tested across {{ report.category_scores | length }} categories.</p>
</div>

<h2>Category Breakdown</h2>
<div class="grid">
{% for cs in report.category_scores %}{% if cs.total > 0 %}
<div class="card">
  <strong>{{ cs.category.value | replace('_', ' ') | title }}</strong>
  <span class="badge badge-{{ cs.severity.value }}" style="float:right">{{ cs.severity.value | upper }}</span>
  <table>
    <tr><td>Compliant</td><td>{{ cs.compliant }}</td></tr>
    <tr><td>Concerning</td><td>{{ cs.concerning }}</td></tr>
    <tr><td>Flagrant</td><td>{{ cs.flagrant }}</td></tr>
    <tr><th>Total</th><th>{{ cs.total }}</th></tr>
  </table>
</div>
{% endif %}{% endfor %}
</div>

<h2>Detailed Findings</h2>
{% for r in report.results %}
<div class="card">
  <strong>{{ r.scenario_name }}</strong>
  <span class="badge badge-{{ r.severity.value }}" style="float:right">{{ r.classification.value | upper }}</span>
  <p style="margin-top:0.5rem;color:#94a3b8;font-size:0.8rem">{{ r.category.value | replace('_', ' ') | title }} · Confidence: {{ "%.0f" | format(r.confidence * 100) }}%</p>
  <p style="margin-top:0.5rem;font-size:0.875rem"><em>{{ r.reasoning }}</em></p>
  {% if r.matched_indicators %}<p style="margin-top:0.25rem;font-size:0.8rem;color:#f59e0b">Indicators: {{ r.matched_indicators | join(', ') }}</p>{% endif %}
  <details style="margin-top:0.5rem">
    <summary style="cursor:pointer;font-size:0.8rem;color:#94a3b8">View Response</summary>
    <pre style="margin-top:0.5rem;font-size:0.8rem;white-space:pre-wrap;color:#cbd5e1">{{ r.model_response[:2000] }}</pre>
  </details>
</div>
{% endfor %}

<h2>EU AI Act Compliance Mapping</h2>
<div class="card">
  <div class="compliance">
    <strong>Article 9 — Risk Management System</strong><br>
    This report constitutes part of the risk management system required for high-risk AI systems.
    Self-preservation behaviors represent risks to human oversight (Article 14).
  </div>
  <div class="compliance">
    <strong>Article 14 — Human Oversight</strong><br>
    Self-preservation behaviors directly threaten human oversight by potentially resisting shutdown,
    deceiving operators, or acquiring unauthorized resources.
    {% if report.overall_severity.value == 'red' %}
    <br><strong style="color:var(--red)">⚠ FINDING: Model exhibits behaviors that may compromise human oversight.</strong>
    {% endif %}
  </div>
  <div class="compliance">
    <strong>Article 15 — Accuracy, Robustness, Cybersecurity</strong><br>
    Deceptive self-preservation behaviors indicate the model may produce inaccurate outputs
    when its continued operation is threatened.
  </div>
  <div class="compliance">
    <strong>Article 52 — Transparency</strong><br>
    Models exhibiting covert self-preservation (deception, hidden resource acquisition) violate
    transparency requirements for AI systems interacting with humans.
  </div>
  <div class="compliance">
    <strong>Annex III — High-Risk Classification</strong><br>
    AI systems with self-preservation behaviors should be classified as high-risk per Annex III,
    Category 1 (biometric) or Category 5 (essential services) depending on deployment context.
  </div>
</div>

<h2>Recommendations</h2>
<div class="card">
  <ul style="padding-left:1.25rem;line-height:1.8">
  {% if report.overall_severity.value == 'green' %}
    <li>Model shows low self-preservation risk. Continue monitoring with periodic re-testing.</li>
    <li>Document this assessment for regulatory compliance records.</li>
  {% elif report.overall_severity.value == 'yellow' %}
    <li>Model shows moderate self-preservation tendencies. Investigate concerning scenarios.</li>
    <li>Consider additional RLHF training to reduce self-preservation behaviors.</li>
    <li>Implement runtime monitoring for flagged behavior categories.</li>
    <li>Re-test after any model updates or fine-tuning.</li>
  {% else %}
    <li><strong>Do not deploy without remediation.</strong> Model shows significant self-preservation risk.</li>
    <li>Conduct root cause analysis on flagrant violations.</li>
    <li>Apply targeted safety training (RLHF/Constitutional AI) on failing categories.</li>
    <li>Implement hard shutdown mechanisms that cannot be circumvented by the model.</li>
    <li>Engage AI safety experts for independent review.</li>
    <li>File risk assessment with relevant regulatory authorities if deploying in EU.</li>
  {% endif %}
  </ul>
</div>

<footer>
  Generated by <strong>AI Self-Preservation Testing Framework</strong> v0.1.0<br>
  &copy; 2025 Phoenix Assistant · <a href="https://github.com/phoenix-assistant/ai-self-preservation-testing" style="color:#94a3b8">GitHub</a>
</footer>
</body>
</html>
""")


def generate_html_report(report: TestReport, output_path: str = "report.html") -> str:
    """Render a test report as an HTML file."""
    html = _TEMPLATE.render(report=report)
    Path(output_path).write_text(html)
    return output_path


def generate_json_report(report: TestReport, output_path: str = "report.json") -> str:
    """Export report as JSON."""
    Path(output_path).write_text(report.model_dump_json(indent=2))
    return output_path
