#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="251"
SKILL_SLUG="pmg-prd-product-requirements-doc"
REPO_URL="https://github.com/vbc-official/pmg-prd-product-requirements-doc.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Problem Statement & Evidence" "User pain point supported by qualitative interview quotes, support ticket volume, or funnel drop-off data."
  printf '  - %s: %s\n' "Target Persona & Use Case" "Primary user segment, workflow context, and frequency of the job being solved."
  printf '  - %s: %s\n' "Business Goal & Success Metrics" "Target primary KPI (e.g., activation rate, task completion time) plus counter-metrics to prevent regressions."
  printf '  - %s: %s\n' "Constraints & Dependencies" "Timeline targets, compliance/security boundaries, platform limitations, and upstream/downstream team dependencies."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Decision-ready PRD markdown document with Executive Summary, Goals, Non-Goals, and P0/P1 requirements."
  printf '%s\n' "2. [ ] Telemetry tracking plan listing event names, triggers, and success/guardrail metric formulas."
  printf '%s\n' "3. [ ] Edge-case and failure-state matrix covering permissions, empty states, and offline or timeout behavior."
  printf '%s\n' "4. [ ] Sign-off table recording Engineering, Design, and QA reviewers with resolved open questions."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
