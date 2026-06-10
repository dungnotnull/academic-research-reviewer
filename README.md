# 🎓 Academic Research Reviewer

> *Comprehensive, unsparing peer review for Master's and PhD research.*

A Claude Agent Skill that reviews academic research papers with the rigor of a senior dissertation committee — 10 dimensions, 8 phases, formal reviewer comments, and a weighted score from 0–10.

---

## The Problem It Solves

Graduate students submit theses and papers not knowing:
- Whether their methodology can actually answer their research question
- If their literature review is critical enough for doctoral level
- Whether their statistical analysis is correctly reported
- If their "contribution" is genuinely original
- What a real peer reviewer would say

This skill tells them — before they submit.

---

## What Makes This Different

- **Strict**: Applies doctoral-committee standards, not supportive-advisor standards
- **Specific**: Every issue cited by section, paragraph, and exact problem
- **Calibrated**: Different standards for PhD vs. Master's, different fields
- **Actionable**: Every critical issue includes a fix direction
- **Complete**: 10 dimensions, 5 output documents, one weighted score

---

## Quick Start

### Option A: Pure AI (attach paper and say:)
> "Review this PhD dissertation using the academic-research-reviewer skill"

### Option B: Script-Assisted

```bash
# Validate input
python3 hooks/pre_submission_check.py --input paper.txt --level phd

# Automated pre-screening
python3 scripts/analyze_paper.py --input paper.txt --output analysis.json --report

# After AI review, generate all 5 output documents
python3 scripts/generate_review.py --scores scores.json --level phd --title "My Thesis"

# Validate completed review
python3 hooks/post_review_check.py --review-dir ./review-output
```

---

## 8-Phase Review Workflow

| Phase | Focus | Key Output |
|-------|-------|-----------|
| 1 | Initial Triage | Submission Profile Card |
| 2 | Research Problem | RQ quality, novelty, significance |
| 3 | Literature Review | Coverage, depth, gap identification |
| 4 | Methodology | Design, sampling, validity |
| 5 | Data & Analysis | Statistical/qualitative rigor |
| 6 | Argumentation | Logic, discussion, writing |
| 7 | Contribution & Ethics | Originality, IRB, integrity |
| 8 | Verdict | Weighted score + 5 documents |

---

## 5 Output Documents

| File | Contents |
|------|---------|
| `REVIEW_REPORT.md` | Full phase-by-phase review |
| `SCORECARD.md` | Visual scoring matrix with verdict |
| `CRITICAL_ISSUES.md` | All Critical + Major issues with fixes |
| `REVISION_CHECKLIST.md` | Prioritized action list for the author |
| `REVIEWER_COMMENTS.md` | Formal peer review format (paste-ready) |

---

## Verdict Scale

| Score | Decision |
|-------|---------|
| 9.0–10.0 | ✅ ACCEPT |
| 7.5–8.9 | 🟡 ACCEPT WITH MINOR REVISIONS |
| 6.0–7.4 | 🟠 MAJOR REVISIONS REQUIRED |
| 4.0–5.9 | 🔴 REJECT AND RESUBMIT |
| 0–3.9 | 💀 REJECT |

---

## Supported Paper Types

Master's Thesis · PhD Dissertation · Journal Article · Conference Paper · Research Proposal · Capstone Project

## Supported Disciplines

Social Sciences · Health Sciences · Computer Science · Business · Education · Engineering · Humanities · Law · Environmental Sciences · Applied Linguistics

---

## Sample Finding (from Worked Example)

```
🔴 CRITICAL-004: Causal Design Mismatch
Phase: 4 — Methodology
Location: Results and Discussion sections, throughout

Issue: The study uses a cross-sectional survey but the Discussion section 
repeatedly uses causal language ("social media harms academic performance", 
"leads to lower GPA"). Cross-sectional correlational designs cannot 
establish causation — they cannot determine temporal precedence and 
cannot rule out confounding variables.

Why it matters: This invalidates the central contribution claim and all 
policy implications derived from it.

Required fix: Replace all causal language with correlational language 
throughout ("was associated with", "negatively correlated with"). If 
causal inference is required for the contribution, redesign as a 
longitudinal or experimental study.
```

---

*Part of the Claude Agent Skill ecosystem.*
