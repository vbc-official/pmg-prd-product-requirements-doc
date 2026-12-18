# Writing Sharp, Decision-Ready Product Requirements Documents (PRDs) (Viết tài liệu yêu cầu sản phẩm (PRD) sắc bén, sẵn sàng ra quyết định)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-prd-product-requirements-doc` | **License:** MIT

- **EN:** Authors concise, decision-ready Product Requirements Documents (PRDs) with quantified problem statements, explicit non-goals, measurable success metrics, edge-case specifications, and clear engineering handoff criteria.
- **VI:** **Viết tài liệu yêu cầu sản phẩm (PRD) sắc bén, sẵn sàng ra quyết định** - Soạn thảo tài liệu PRD súc tích, định hướng quyết định với phát biểu vấn đề định lượng, phạm vi không thực hiện rõ ràng, chỉ số thành công đo được, kịch bản biên và tiêu chí bàn giao kỹ thuật.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Writing Sharp, Decision-Ready Product Requirements Documents (PRDs)** (**Viết tài liệu yêu cầu sản phẩm (PRD) sắc bén, sẵn sàng ra quyết định**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Kicking off a new product initiative or major feature that requires alignment across product, design, engineering, and QA.
- Replacing sprawling, ambiguous specification docs with a structured decision record before engineering estimation.
- Documenting explicit scope boundaries, non-goals, and rollout guardrails for high-visibility releases.
- Reviewing an existing draft PRD to identify missing edge cases, unmeasured outcomes, or hidden technical assumptions.

**Sample Prompts (EN / VI):**
- *"Use `pmg-prd-product-requirements-doc` to execute Writing Sharp, Decision-Ready Product Requirements Documents (PRDs) for my current project."*
- *"Áp dụng skill `pmg-prd-product-requirements-doc` (Viết tài liệu yêu cầu sản phẩm (PRD) sắc bén, sẵn sàng ra quyết định) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Writing Sharp, Decision-Ready Product Requirements Documents (PRDs)."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lead with the customer problem, evidence, and business impact before proposing any UI or technical solution.
- Make non-goals as explicit as goals so scope creep is caught during review rather than mid-sprint.
- Pair every functional requirement with measurable success metrics, guardrail metrics, and failure-state behavior.
- Keep PRDs living until launch: record major trade-offs and open questions with owners and due dates.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Problem Statement & Evidence** | User pain point supported by qualitative interview quotes, support ticket volume, or funnel drop-off data. |
| **Target Persona & Use Case** | Primary user segment, workflow context, and frequency of the job being solved. |
| **Business Goal & Success Metrics** | Target primary KPI (e.g., activation rate, task completion time) plus counter-metrics to prevent regressions. |
| **Constraints & Dependencies** | Timeline targets, compliance/security boundaries, platform limitations, and upstream/downstream team dependencies. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Problem Statement & Evidence": "<User pain point supported by qualitative intervi>",
  "Target Persona & Use Case": "<Primary user segment, workflow context, and freq>",
  "Business Goal & Success Metrics": "<Target primary KPI (e.g., activation rate, task >",
  "Constraints & Dependencies": "<Timeline targets, compliance/security boundaries>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Frame the Problem and Strategic Context
  - Write a 3-sentence executive summary covering who is affected, what breaks today, and why solving it now matters.
  - Attach quantitative baseline metrics and verbatim customer evidence so readers can verify urgency without a meeting.

### Step 2: Define Goals, Non-Goals, and Success Criteria
  - List 2 to 4 SMART outcome goals alongside 1 to 2 guardrail metrics (e.g., latency, error rate, support tickets).
  - Write an explicit Non-Goals section naming adjacent requests that are intentionally deferred to future iterations.

### Step 3: Specify User Flows and Functional Requirements
  - Break the core journey into numbered requirements prioritized as P0 (must-ship), P1 (fast-follow), or P2 (nice-to-have).
  - Document empty states, loading states, permission boundaries, and error recovery paths for every critical interaction.

### Step 4: Align on Analytics, Rollout, and Risks
  - Define exact telemetry events, properties, and dashboard queries needed to evaluate the launch.
  - Specify feature flag strategy, staged rollout percentages, and rollback triggers in case guardrail metrics degrade.

### Step 5: Run Pre-Engineering Sign-Off Review
  - Resolve all open questions with named owners from Design, Engineering, Security, and GTM before sprint commitment.
  - Freeze P0 scope and link the PRD to the corresponding epic, design file, and technical RFC.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Problem-to-Solution Ratio: Spend at least 25% of the PRD on problem framing, evidence, and trade-offs before detailing requirements.
- Every P0 requirement must map 1-to-1 to at least one acceptance test and one analytics event.
- Open Questions Rule: No PRD enters sprint execution with unresolved P0 blockers or unowned questions.
- One-Page Digest Rule: Any reviewer must be able to grasp scope, impact, and risks within 3 minutes from the top summary.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing a UI walkthrough disguised as a PRD without explaining the underlying user problem or measurable outcome.
- [!] Omitting non-goals, leading stakeholders to assume edge requests are implicitly included in v1.
- [!] Specifying only the happy path and leaving permissions, rate limits, empty states, and error messages to guesswork.
- [!] Treating the PRD as immutable after kickoff instead of logging scope changes and approved trade-offs.

### Verification Checklist
- [ ] Decision-ready PRD markdown document with Executive Summary, Goals, Non-Goals, and P0/P1 requirements.
- [ ] Telemetry tracking plan listing event names, triggers, and success/guardrail metric formulas.
- [ ] Edge-case and failure-state matrix covering permissions, empty states, and offline or timeout behavior.
- [ ] Sign-off table recording Engineering, Design, and QA reviewers with resolved open questions.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-prd-product-requirements-doc.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-prd-product-requirements-doc` (Windows) or `~/.gemini/config/plugins/pmg-prd-product-requirements-doc` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-prd-product-requirements-doc/` into `.agents/skills/pmg-prd-product-requirements-doc` or `.claude/skills/pmg-prd-product-requirements-doc`.

### Repository Layout / Cấu trúc tệp
```text
pmg-prd-product-requirements-doc/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-prd-product-requirements-doc/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
