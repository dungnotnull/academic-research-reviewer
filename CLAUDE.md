# CLAUDE.md — Academic Research Reviewer

## Project Identity

**Name:** `academic-research-reviewer`
**Type:** Claude Agent Skill — Multi-Phase Harness Workflow
**Version:** 1.0.0
**Category:** Academic / Research Quality Assessment
**Language:** English (reviews English-language papers; notes non-native writing)

---

## What This Skill Does

Performs comprehensive, rigorous, multi-dimensional peer review of academic research papers at **Master's** and **PhD** levels. Applies the standards of doctoral dissertation committees at R1 research universities and top-tier peer-reviewed journals.

### The One-Sentence Pitch
> "Give me your thesis or paper — no matter what level — and I will review it with the unsparing rigor of a senior dissertation committee, telling you exactly what will fail, what needs fixing, and what will pass."

---

## Skill Architecture

```
academic-research-reviewer/
│
├── SKILL.md                              ← Entry point: 8-phase harness
│
├── sub-skills/
│   ├── initial-triage.md                 ← Phase 1: Structural check
│   ├── research-problem-reviewer.md      ← Phase 2: Problem, RQ, novelty
│   ├── literature-review-auditor.md      ← Phase 3: LR quality audit
│   ├── methodology-auditor.md            ← Phase 4: Methods deep audit
│   ├── data-analysis-auditor.md          ← Phase 5: Analysis rigor
│   ├── argumentation-writing-auditor.md  ← Phase 6: Argument + writing
│   ├── contribution-ethics-auditor.md    ← Phase 7: Contribution + ethics
│   └── synthesis-verdict.md              ← Phase 8: Score + verdict
│
├── scripts/
│   ├── analyze_paper.py                  ← Automated pre-screening
│   └── generate_review.py                ← Score calculator + 5 output docs
│
├── hooks/
│   ├── pre_submission_check.py           ← Input validation
│   └── post_review_check.py              ← Output quality gate
│
├── references/
│   ├── academic-standards.md             ← Stats benchmarks + thresholds
│   ├── field-specific-standards.md       ← Discipline-specific adjustments
│   └── worked-example.md                 ← Full sample review
│
├── checklists/
│   ├── masters-thesis-checklist.md       ← 10-section Master's checklist
│   └── phd-dissertation-checklist.md     ← 10-section PhD checklist
│
├── assets/
│   └── sample-scorecard.md              ← Sample scorecard output
│
├── CLAUDE.md                             ← This file
├── PROJECT-detail.md
└── PROJECT-DEVELOPMENT-PHASE-TRACKING.md
```

---

## 10-Dimension Review Framework

| # | Dimension | PhD Weight | Master's Weight |
|---|-----------|-----------|----------------|
| 1 | Research Problem & Significance | 15% | 12% |
| 2 | Literature Review Quality | 12% | 14% |
| 3 | Theoretical Framework | 10% | 10% |
| 4 | Research Methodology | 20% | 20% |
| 5 | Data Quality & Analysis | 15% | 15% |
| 6 | Results Presentation | 8% | 8% |
| 7 | Discussion & Interpretation | 10% | 10% |
| 8 | Conclusions & Contributions | 5% | 6% |
| 9 | Academic Writing & Structure | 3% | 3% |
| 10 | Ethics & Research Integrity | 2% | 2% |

---

## Verdict Scale

| Score | Decision |
|-------|---------|
| 9.0–10.0 | ACCEPT |
| 7.5–8.9 | ACCEPT WITH MINOR REVISIONS |
| 6.0–7.4 | MAJOR REVISIONS REQUIRED |
| 4.0–5.9 | REJECT AND RESUBMIT |
| 0–3.9 | REJECT |

---

## Quick Start

### Pure AI Mode
Attach paper and say: _"Review this [PhD dissertation / Master's thesis] using the academic-research-reviewer skill"_

### Script-Assisted Mode (large papers)
```bash
# 1. Pre-check input
python3 hooks/pre_submission_check.py --input paper.txt --level phd

# 2. Automated pre-screening
python3 scripts/analyze_paper.py --input paper.txt --output analysis.json --report

# 3. Feed analysis.json to AI agent for full 8-phase review

# 4. Generate score-based outputs
python3 scripts/generate_review.py --scores scores.json --level phd --title "My Thesis"

# 5. Validate completed review
python3 hooks/post_review_check.py --review-dir ./review-output
```

---

## Output Documents

| File | Contents |
|------|---------|
| `REVIEW_REPORT.md` | Complete phase-by-phase review |
| `SCORECARD.md` | Visual scoring matrix + verdict |
| `CRITICAL_ISSUES.md` | All Critical + Major issues with fixes |
| `REVISION_CHECKLIST.md` | Prioritized action items for author |
| `REVIEWER_COMMENTS.md` | Formal peer review format |

---

## Supported Paper Types

- Master's Thesis (full or chapters)
- PhD Dissertation (full or chapters)
- Journal Articles (empirical, review, theoretical)
- Conference Papers
- Research Proposals
- Capstone Projects

---

## Supported Disciplines

Social Sciences · Health Sciences · Computer Science · Business/Management · Education · Engineering · Humanities · Law · Environmental Sciences · Applied Linguistics · Interdisciplinary

---

## Tone Policy

Reviews are **direct, specific, and evidence-based**. They are never:
- Sycophantic
- Vague ("needs more work")
- Personal ("the author doesn't understand...")

Every issue must cite: location + severity + specific description + fix direction.

---

## Supplementary Sub-Skills (v1.1.0)

In addition to the 8-phase review workflow, four supplementary sub-skills can be invoked on demand:

| Sub-Skill | Trigger | Purpose |
|-----------|---------|---------|
| idea-evaluator.md | evaluate this idea, score this idea, assess feasibility, novelty check | Research idea evaluation with 5-dimension framework, fatal-flaws audit, paradigm-shift probe |
| paper-structure-auditor.md | check paper structure, audit logic chain, verify contribution alignment | Paper logical structure audit: Introduction flowchart, contribution alignment, running example |
| figure-quality-auditor.md | check my figures, audit my figures, are my charts professional | Figure and visualization quality audit against top-venue standards |
| pre-submission-reviewer.md | pre-submission review, audit before submission, check the draft | 5-dimension pre-submission review: macro logic, writing, grammar, format, figures |

**Integration with Supervisor-Skills**: The supplementary sub-skills and new references are adapted from and inspired by the [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) project, which provides AI skills for the research creation lifecycle (idea evaluation, paper structure, figure design, pre-submission review). Our project extends these into a review/audit context, adding academic rigor frameworks and severity classification.

---

## Dependencies

Python scripts require no external packages (stdlib only).

Optional: `pip install nltk spacy` for enhanced linguistic analysis (not required).
