#!/usr/bin/env python3
"""Python runner and input validator for pmg-prd-product-requirements-doc."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "251",
  "slug": "pmg-prd-product-requirements-doc",
  "title": "Writing Sharp, Decision-Ready Product Requirements Documents (PRDs)",
  "description": "Authors concise, decision-ready Product Requirements Documents (PRDs) with quantified problem statements, explicit non-goals, measurable success metrics, edge-case specifications, and clear engineering handoff criteria.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Problem Statement & Evidence",
      "detail": "User pain point supported by qualitative interview quotes, support ticket volume, or funnel drop-off data."
    },
    {
      "field": "Target Persona & Use Case",
      "detail": "Primary user segment, workflow context, and frequency of the job being solved."
    },
    {
      "field": "Business Goal & Success Metrics",
      "detail": "Target primary KPI (e.g., activation rate, task completion time) plus counter-metrics to prevent regressions."
    },
    {
      "field": "Constraints & Dependencies",
      "detail": "Timeline targets, compliance/security boundaries, platform limitations, and upstream/downstream team dependencies."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Frame the Problem and Strategic Context",
      "actions": [
        "Write a 3-sentence executive summary covering who is affected, what breaks today, and why solving it now matters.",
        "Attach quantitative baseline metrics and verbatim customer evidence so readers can verify urgency without a meeting."
      ]
    },
    {
      "stepTitle": "Define Goals, Non-Goals, and Success Criteria",
      "actions": [
        "List 2 to 4 SMART outcome goals alongside 1 to 2 guardrail metrics (e.g., latency, error rate, support tickets).",
        "Write an explicit Non-Goals section naming adjacent requests that are intentionally deferred to future iterations."
      ]
    },
    {
      "stepTitle": "Specify User Flows and Functional Requirements",
      "actions": [
        "Break the core journey into numbered requirements prioritized as P0 (must-ship), P1 (fast-follow), or P2 (nice-to-have).",
        "Document empty states, loading states, permission boundaries, and error recovery paths for every critical interaction."
      ]
    },
    {
      "stepTitle": "Align on Analytics, Rollout, and Risks",
      "actions": [
        "Define exact telemetry events, properties, and dashboard queries needed to evaluate the launch.",
        "Specify feature flag strategy, staged rollout percentages, and rollback triggers in case guardrail metrics degrade."
      ]
    },
    {
      "stepTitle": "Run Pre-Engineering Sign-Off Review",
      "actions": [
        "Resolve all open questions with named owners from Design, Engineering, Security, and GTM before sprint commitment.",
        "Freeze P0 scope and link the PRD to the corresponding epic, design file, and technical RFC."
      ]
    }
  ],
  "rules": [
    "Problem-to-Solution Ratio: Spend at least 25% of the PRD on problem framing, evidence, and trade-offs before detailing requirements.",
    "Every P0 requirement must map 1-to-1 to at least one acceptance test and one analytics event.",
    "Open Questions Rule: No PRD enters sprint execution with unresolved P0 blockers or unowned questions.",
    "One-Page Digest Rule: Any reviewer must be able to grasp scope, impact, and risks within 3 minutes from the top summary."
  ],
  "pitfalls": [
    "Writing a UI walkthrough disguised as a PRD without explaining the underlying user problem or measurable outcome.",
    "Omitting non-goals, leading stakeholders to assume edge requests are implicitly included in v1.",
    "Specifying only the happy path and leaving permissions, rate limits, empty states, and error messages to guesswork.",
    "Treating the PRD as immutable after kickoff instead of logging scope changes and approved trade-offs."
  ],
  "checklist": [
    "Decision-ready PRD markdown document with Executive Summary, Goals, Non-Goals, and P0/P1 requirements.",
    "Telemetry tracking plan listing event names, triggers, and success/guardrail metric formulas.",
    "Edge-case and failure-state matrix covering permissions, empty states, and offline or timeout behavior.",
    "Sign-off table recording Engineering, Design, and QA reviewers with resolved open questions."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
