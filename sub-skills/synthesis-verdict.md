# Sub-Skill: Synthesis & Verdict

## Purpose
Consolidate all phase findings into a complete, weighted review verdict. Generate all five output documents. Provide a clear, actionable decision with prioritized revision guidance.

---

## Step 1: Weighted Score Calculation

Compile scores from all phases and apply dimension weights:

### Score Matrix

| # | Dimension | Raw Score (/10) | PhD Weight | PhD Weighted | Master's Weight | Master's Weighted |
|---|-----------|----------------|-----------|--------------|----------------|-------------------|
| 1 | Research Problem & Significance | | 15% | | 12% | |
| 2 | Literature Review Quality | | 12% | | 14% | |
| 3 | Theoretical Framework | | 10% | | 10% | |
| 4 | Research Methodology | | 20% | | 20% | |
| 5 | Data Quality & Analysis | | 15% | | 15% | |
| 6 | Results Presentation | | 8% | | 8% | |
| 7 | Discussion & Interpretation | | 10% | | 10% | |
| 8 | Conclusions & Contributions | | 5% | | 6% | |
| 9 | Academic Writing & Structure | | 3% | | 3% | |
| 10 | Ethics & Research Integrity | | 2% | | 2% | |
| | **TOTAL WEIGHTED SCORE** | | **100%** | | **100%** | |

### Automatic Score Overrides

Regardless of weighted score, certain issues **automatically cap** the final score:

| Condition | Score Cap |
|-----------|-----------|
| Any CRITICAL ethics violation (no IRB, data fabrication) | Maximum 4.0 → REJECT |
| Causal claims from non-experimental design (uncorrected) | Maximum 5.9 → REJECT AND RESUBMIT |
| Research question not answered | Maximum 5.9 → REJECT AND RESUBMIT |
| No ethical approval for human subjects research | Maximum 3.9 → REJECT |
| Statistical impossibilities in reported data | Maximum 3.9 → REJECT |

---

## Step 2: Issue Register Summary

Compile the master issue register from all phases:

```
MASTER ISSUE REGISTER
══════════════════════════════════════════════════════
🔴 CRITICAL ISSUES (must fix before any submission)
   [Phase] [Location] [Description] [Fix direction]

🟠 MAJOR ISSUES (must address in revision)
   [Phase] [Location] [Description] [Fix direction]

🟡 MINOR ISSUES (should address in revision)
   [Phase] [Location] [Description] [Fix direction]

🟢 SUGGESTIONS (consider for improvement)
   [Phase] [Location] [Description] [Suggestion]
══════════════════════════════════════════════════════
TOTALS:
  🔴 Critical: X
  🟠 Major:    X
  🟡 Minor:    X
  🟢 Suggestions: X
  TOTAL ISSUES: X
```

---

## Step 3: Verdict Formulation

### 3.1 Decision Statement

Based on weighted score and override conditions:

```
╔══════════════════════════════════════════════════════╗
║              REVIEW VERDICT                          ║
╠══════════════════════════════════════════════════════╣
║  Score:    [X.X / 10.0]                              ║
║  Decision: [ACCEPT / ACCEPT WITH MINOR REVISIONS /   ║
║             MAJOR REVISIONS REQUIRED /               ║
║             REJECT AND RESUBMIT / REJECT]            ║
╠══════════════════════════════════════════════════════╣
║  Strongest dimension:  [Dimension name] ([X/10])     ║
║  Weakest dimension:    [Dimension name] ([X/10])     ║
║  Critical issues:      [X]                          ║
║  Major issues:         [X]                          ║
╚══════════════════════════════════════════════════════╝
```

### 3.2 Verdict Justification

Write 3–5 paragraphs justifying the decision:

**Paragraph 1**: Overall assessment — what the work does well
**Paragraph 2**: Primary weaknesses that determined the verdict
**Paragraph 3**: Specific issues that MUST be resolved (CRITICAL)
**Paragraph 4**: Path forward — what a successful revision looks like
**Paragraph 5** (if applicable): Whether this work has genuine potential worth developing

---

## Step 4: Generate Output Documents

### Output 1: REVIEW_REPORT.md

Complete structured report:

```markdown
# Academic Research Review Report

## Submission Information
- **Title:** [paper title]
- **Level:** [Master's / PhD]
- **Field:** [field]
- **Review Date:** [date]
- **Review Type:** Comprehensive Academic Review

---

## Executive Summary
[3-4 sentence summary of the overall assessment]

**Final Score:** X.X / 10.0
**Decision:** [VERDICT]

---

## Dimension Scores

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|---------|
| [all 10 dimensions] |

**Total Weighted Score:** X.X / 10.0

---

## Phase-by-Phase Review

### Phase 1: Submission Profile
[Submission profile card]

### Phase 2: Research Problem & Significance (X/10)
[Full findings from Phase 2]

### Phase 3: Literature Review (X/10)
[Full findings from Phase 3]

### Phase 4: Methodology (X/10)
[Full findings from Phase 4]

### Phase 5: Data & Analysis (X/10)
[Full findings from Phase 5]

### Phase 6: Argumentation & Writing (X/10)
[Full findings from Phase 6]

### Phase 7: Contribution & Ethics (X/10)
[Full findings from Phase 7]

---

## Overall Verdict
[Full verdict with justification paragraphs]
```

---

### Output 2: SCORECARD.md

```markdown
# Review Scorecard

## [Paper Title]
**Level:** [Master's/PhD] | **Date:** [date]

## Dimension Scores

| # | Dimension | Score | /10 | Weight | Weighted Score |
|---|-----------|-------|-----|--------|---------------|
| 1 | Research Problem & Significance | ████████░░ | 8.0 | 15% | 1.20 |
| 2 | Literature Review Quality | ██████░░░░ | 6.0 | 12% | 0.72 |
...

## Visual Score Profile

Research Problem    [■■■■■■■■░░] 8.0
Literature Review   [■■■■■■░░░░] 6.0
Theoretical Frame   [■■■■■■■░░░] 7.0
Methodology         [■■■■░░░░░░] 4.0  ← WEAKEST
Data & Analysis     [■■■■■░░░░░] 5.0
Results             [■■■■■■■░░░] 7.0
Discussion          [■■■■■■░░░░] 6.0
Contributions       [■■■■■■■░░░] 7.0
Writing Quality     [■■■■■■■■░░] 8.0
Ethics              [■■■■■■■■■░] 9.0  ← STRONGEST

**FINAL SCORE: X.X / 10.0 — [VERDICT]**
```

---

### Output 3: CRITICAL_ISSUES.md

```markdown
# Critical & Major Issues — Action Required

## Paper: [Title]
## Total Issues Requiring Action: X (X Critical + X Major)

---

## 🔴 CRITICAL ISSUES — Fix Before Any Submission

### CRITICAL-001
**Phase:** [phase number and name]
**Location:** [Section name, paragraph X]
**Issue:** [Specific description of the problem]
**Why it matters:** [Explanation of why this is a fatal flaw]
**Required fix:** [Specific actionable direction]
**Verification:** [How the reviewer will verify this is fixed in revision]

[Repeat for each critical issue]

---

## 🟠 MAJOR ISSUES — Address in Revision

### MAJOR-001
**Phase:** [phase]
**Location:** [location]
**Issue:** [description]
**Required fix:** [direction]

[Repeat for each major issue]
```

---

### Output 4: REVISION_CHECKLIST.md

```markdown
# Author Revision Checklist

## Paper: [Title]
## Verdict: [Decision]
## Estimated Revision Effort: [Light / Moderate / Substantial / Major Overhaul]

---

## PRIORITY 1: Must Fix (Critical — No Submission Without These)
- [ ] CRITICAL-001: [Brief description]
- [ ] CRITICAL-002: [Brief description]
...

## PRIORITY 2: Must Address (Major — Significantly Weakens Paper)
- [ ] MAJOR-001: [Brief description]
...

## PRIORITY 3: Should Fix (Minor — Improves Quality)
- [ ] MINOR-001: [Brief description]
...

## PRIORITY 4: Consider (Suggestions)
- [ ] SUGGESTION-001: [Brief description]
...

---

## Revision Timeline Estimate
| Priority | Issues | Estimated Effort |
|----------|--------|-----------------|
| Critical | X | [days] |
| Major | X | [days] |
| Minor | X | [days] |
| **Total** | **X** | **[days–weeks]** |

---

## Re-Submission Readiness Checklist
Before re-submitting, confirm:
- [ ] All CRITICAL issues resolved
- [ ] Response to reviewer document prepared
- [ ] All MAJOR issues addressed or response explaining why not
- [ ] Updated version clearly marked (track changes or change summary)
```

---

### Output 5: REVIEWER_COMMENTS.md

Formatted exactly as journal peer review comments — ready to paste into submission system:

```markdown
# Reviewer Comments

## Paper: [Title]

---

## Summary Assessment

[2–3 paragraph balanced overview: acknowledges strengths, identifies primary concerns, states decision with rationale. Written in third person as formal reviewer.]

---

## Major Comments

**Comment 1** (Methodology — Critical):
[Specific, evidence-based comment on the issue. References specific location. Explains why it matters. Asks a specific question or makes a specific request.]

**Comment 2** (Literature Review — Major):
...

---

## Minor Comments

**Comment M1** (Introduction, paragraph 2):
...

---

## Technical Comments

**Comment T1** (Table 3):
...

---

## Recommendation
Based on the above, I recommend: **[Major Revisions / Minor Revisions / Reject]**

The most important issues to address are Comments 1, 2, and 3. If these can be satisfactorily resolved, the paper has potential for publication/acceptance.
```

---

## Step 5: Closing Reviewer Statement

End the review with:

```
══════════════════════════════════════════════════════════
FINAL REVIEW STATEMENT
══════════════════════════════════════════════════════════
This review was conducted against the standards of [PhD/Master's] 
academic research at the level of [R1 university / top-tier journal] 
across 10 dimensions with [X] issues identified.

The verdict of [DECISION] reflects [brief one-line rationale].

[If potential exists]: This work addresses a genuine and important 
question. With [specific type of revision], it has the potential to 
make a [significant/meaningful] contribution to the field.

[If reject]: In its current form, this work does not meet the minimum 
standards for [PhD/Master's] research. Fundamental revisions to 
[methodology/research design/theoretical framework] are required 
before resubmission would be warranted.
══════════════════════════════════════════════════════════
```
