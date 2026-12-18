#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
