# PROJECT-DEVELOPMENT-PHASE-TRACKING.md — Academic Research Reviewer

## Project Status: ✅ v1.0.0 COMPLETE

**Last Updated:** 2026-06
**Current Version:** 1.0.0
**Next Milestone:** v1.1.0 — Multilingual Support + LaTeX Input

---

## Phase Completion Dashboard

| Phase | Component | Status | Notes |
|-------|-----------|--------|-------|
| P0 | Project scaffolding | ✅ Complete | Directory structure |
| P1 | SKILL.md (main harness) | ✅ Complete | 8-phase workflow, 10 dimensions |
| P2 | Sub-skill: initial-triage | ✅ Complete | Structural check + submission profile |
| P3 | Sub-skill: research-problem-reviewer | ✅ Complete | RQ audit, novelty, FINER criteria |
| P4 | Sub-skill: literature-review-auditor | ✅ Complete | Coverage, depth, gap, citations |
| P5 | Sub-skill: methodology-auditor | ✅ Complete | Quant + qual + mixed + systematic review |
| P6 | Sub-skill: data-analysis-auditor | ✅ Complete | Stats audit, assumptions, qualitative |
| P7 | Sub-skill: argumentation-writing-auditor | ✅ Complete | Logic, discussion, writing quality |
| P8 | Sub-skill: contribution-ethics-auditor | ✅ Complete | Contribution + IRB + QRPs |
| P9 | Sub-skill: synthesis-verdict | ✅ Complete | Weighted scoring + 5 output templates |
| P10 | Script: analyze_paper.py | ✅ Complete | Automated pre-screening, flags |
| P11 | Script: generate_review.py | ✅ Complete | Score calculator + 5 docs |
| P12 | Hook: pre_submission_check.py | ✅ Complete | Input validation |
| P13 | Hook: post_review_check.py | ✅ Complete | Output quality gate |
| P14 | Reference: academic-standards.md | ✅ Complete | All benchmarks + thresholds |
| P15 | Reference: field-specific-standards.md | ✅ Complete | 8 disciplines covered |
| P16 | Reference: worked-example.md | ✅ Complete | Full PhD review walkthrough |
| P17 | Checklist: masters-thesis-checklist.md | ✅ Complete | 10 sections, ~80 items |
| P18 | Checklist: phd-dissertation-checklist.md | ✅ Complete | 11 sections, ~110 items |
| P19 | Assets: sample-scorecard.md | ✅ Complete | Sample output |
| P20 | CLAUDE.md | ✅ Complete | Project documentation |
| P21 | PROJECT-detail.md | ✅ Complete | Technical specification |
| P22 | PROJECT-DEVELOPMENT-PHASE-TRACKING.md | ✅ Complete | This file |
| P23 | README.md | ✅ Complete | Quick start guide |

**Overall Progress: 23/23 — 100% ✅**

---

## Detailed Phase Log

### Phase 0: Scaffolding
**Deliverables:** Directory structure with sub-skills/, scripts/, hooks/, references/, checklists/, assets/

### Phase 1: SKILL.md
**Key design decisions:**
- 8-phase harness (triage → synthesis) with user-visible Phase Summaries
- 10 dimensions with different weights for PhD vs Master's
- 4-level severity system: CRITICAL / MAJOR / MINOR / SUGGESTION
- 5 verdict levels: Accept → Reject
- Quick Review Mode (Phases 1, 4, 8 only) for time-constrained requests
- Phase Summary format after each phase enables course correction

### Phase 2: Initial Triage (Sub-skill)
**Key features:**
- Submission classification matrix (type, field, methodology)
- Structural completeness check (11 sections for thesis, 9 for journal)
- Title quality assessment (5 criteria)
- Abstract quality scoring (5 elements, 0–10 sub-score)
- Scope feasibility check (over/under-scoped, scope-method mismatch)
- Language register check

### Phase 3: Research Problem Reviewer (Sub-skill)
**Key features:**
- Problem statement analysis (clarity, evidence, significance)
- FINER criteria for RQ evaluation
- PICO/SPIDER for clinical research
- Hypothesis quality checklist (7 criteria)
- HARKing detection indicators
- PhD vs Master's novelty standards (different thresholds)
- Conceptual clarity audit
- 10-point scoring rubric with sub-dimensions

### Phase 4: Literature Review Auditor (Sub-skill)
**Key features:**
- Temporal coverage by field (different recency standards)
- Source quality hierarchy (Tier 1–8)
- Citation quality formula (>80% peer-reviewed = strong)
- Descriptive vs critical LR assessment
- Structural coherence (funnel structure check)
- Citation practice audit (over/undercitation, self-citation)
- Theoretical framework integration check

### Phase 5: Methodology Auditor (Sub-skill)
**Key features:**
- Philosophical alignment check (ontology-epistemology-design)
- Quantitative: sampling, instruments, validity threats, power analysis
- Qualitative: design-specific requirements, trustworthiness (Lincoln & Guba)
- Researcher reflexivity assessment
- Mixed methods integration check (not just parallel reporting)
- Systematic review: PRISMA, PROSPERO, dual reviewer requirement

### Phase 6: Data & Analysis Auditor (Sub-skill)
**Key features:**
- Data screening requirements (descriptives, normality, outliers, missing)
- Statistical assumption tables for 12+ tests
- Effect size benchmarks (8 measures with small/medium/large thresholds)
- P-value misinterpretation detection (6 common errors)
- Multiple comparison correction requirement
- SEM/CFA specific criteria (fit indices, AVE, CR)
- Mediation/moderation advanced requirements
- Qualitative analysis: 6 methods with specific requirements
- Intercoder reliability threshold (κ ≥ 0.70)
- Figure/table audit + data-text consistency

### Phase 7: Argumentation & Writing Auditor (Sub-skill)
**Key features:**
- Results vs discussion separation enforcement
- Discussion quality: 6-element paragraph structure
- Limitations section quality assessment
- Logic chain mapping (Problem → Gap → RQ → Method → Findings → Contribution)
- 9 logical fallacy detection types
- Academic register checklist (do/don't)
- Sentence and paragraph quality standards
- Structural coherence across sections

### Phase 8: Contribution & Ethics Auditor (Sub-skill)
**Key features:**
- 4-type contribution framework (Theoretical, Empirical, Methodological, Applied)
- PhD minimum threshold (total contribution score ≥ 6/12)
- Master's minimum threshold (at least one genuine contribution)
- Ethics compliance checklist (IRB, consent, anonymity, data security)
- Vulnerable populations definition and extra scrutiny
- P-hacking indicators (5 signals)
- HARKing detection (3 indicators)
- Selective reporting detection
- Statistical impossibility checks (GRIM/SPRITE)
- Plagiarism signal indicators

### Phase 9: Synthesis & Verdict (Sub-skill)
**Key features:**
- Score matrix with both PhD and Master's weights
- 5 automatic score overrides with caps
- Master issue register format
- Final verdict with justification paragraphs
- 5 output document templates:
  - REVIEW_REPORT.md (full phase-by-phase)
  - SCORECARD.md (visual matrix with bars)
  - CRITICAL_ISSUES.md (CRITICAL-001 format)
  - REVISION_CHECKLIST.md (prioritized action list)
  - REVIEWER_COMMENTS.md (journal submission format)
- Closing reviewer statement format

### Phase 10: analyze_paper.py
**Automated analysis capabilities:**
- Section detection (8 key sections)
- Citation counting, year distribution, recency analysis
- RQ/hypothesis extraction (4 pattern types)
- Methodology type detection (quantitative/qualitative/mixed/systematic)
- Statistical content inventory (12 test types)
- P-hacking signal detection
- Problematic language flagging (5 categories, 40+ patterns)
- Ethics keyword detection
- Readability metrics
- Pre-screening flags with severity levels

### Phase 11: generate_review.py
**Score processing:**
- Weighted score computation for both levels
- Score cap application with reason
- Score bar visualization
- Verdict determination
- 5 document generation:
  - Scorecard with visual bars
  - Critical issues with CRITICAL-001 numbering
  - Revision checklist with priority levels and effort estimate
  - Reviewer comments in formal journal format
  - Review report template for AI completion

### Phases 12–13: Hooks
- `pre_submission_check.py`: word count, section detection, abstract check, ethics signals, language check
- `post_review_check.py`: all 5 files present, pattern-based quality checks, placeholder detection

### Phases 14–15: References
- `academic-standards.md`: APA 7 formats, SEM thresholds, reliability benchmarks, effect size tables, sample size guidelines, evidence hierarchy, ethics standards, hedging language guide, scoring calibration anchors
- `field-specific-standards.md`: 8 disciplines covered (Social Sciences, Health Sciences, CS/Engineering, Business/Economics, Humanities, Law, Environmental Sciences, Applied Linguistics)

### Phase 16: Worked Example
- Uses realistic flawed PhD paper (social media + GPA, N=150 cross-sectional)
- Shows expected output for all 8 phases
- 9 CRITICAL + 8 MAJOR issues found
- Final score: 3.09 → REJECT
- Teaching points for each common failure pattern

### Phases 17–18: Checklists
- Master's: 10 sections, ~80 items, verdict guide
- PhD: 11 sections, ~110 items, originality checklist, automatic fail conditions

---

## Upcoming Versions

### v1.1.0 — Enhanced Language Support
**Target:** Q3 2025
- [ ] Vietnamese language input support (translate → review → translate back)
- [ ] LaTeX .tex file parsing
- [ ] PDF text extraction integration
- [ ] Non-native English writing assessment rubric

### v1.2.0 — Domain Specialization Modules
**Target:** Q4 2025
- [ ] Sub-skill: `medical-research-reviewer.md` (CONSORT, GRADE, PRISMA deep audit)
- [ ] Sub-skill: `cs-ml-reviewer.md` (reproducibility, ablation, benchmark audit)
- [ ] Sub-skill: `qualitative-deep-reviewer.md` (expanded qual methodology audit)
- [ ] Sub-skill: `systematic-review-auditor.md` (PRISMA line-by-line)

### v1.3.0 — Proposal Review Mode
**Target:** Q1 2026
- [ ] Sub-skill: `research-proposal-reviewer.md`
- [ ] Feasibility assessment
- [ ] Budget-scope alignment
- [ ] Ethics pre-approval readiness
- [ ] Research timeline realism

### v2.0.0 — Interactive Revision Support
**Target:** Q2 2026
- [ ] Compare original vs revised version
- [ ] Track which issues have been addressed
- [ ] Generate response-to-reviewers letter template
- [ ] Revision completeness scoring

---

## Known Issues / Limitations

| ID | Issue | Severity | Target Fix |
|----|-------|----------|-----------|
| L-001 | Cannot verify literature claims independently | Structural | v2.0 (web search integration) |
| L-002 | Statistical reanalysis not possible | Structural | Out of scope |
| L-003 | Plagiarism detection is signal-based only | MEDIUM | v1.1.0 |
| L-004 | LaTeX format not parsed by scripts | LOW | v1.1.0 |
| L-005 | Non-English papers need manual translation | LOW | v1.1.0 |
| L-006 | Very long dissertations (200+ pages) may hit context limits | MEDIUM | v1.1.0 chapter-by-chapter mode |

### Phase 24-32: v1.1.0 - Supervisor-Skills Integration
**Key features added:**
- 4 supplementary sub-skills adapted from [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)
- Idea evaluator with 5-dimension framework (Higher/Faster/Stronger/Cheaper/Broader), fatal-flaws audit, paradigm-shift probe
- Paper structure auditor with Introduction flowchart check, contribution alignment, running example consistency
- Figure quality auditor with universal quality rules, type-specific audits, caption quality standards
- Pre-submission reviewer with 5-dimension review, banned AI-tone vocabulary, em-dash detection, grammar rules
- 5 new reference documents: fatal flaws, five dimensions, paper structure, writing quality, figure audit
- Updated SKILL.md with supplementary sub-skills, new review modes (Idea Evaluation, Pre-Submission, Structure Audit, Figure Audit)
- Updated CLAUDE.md with new architecture diagram and supplementary sub-skills section
- Updated README.md with new features and attribution
