# Sub-Skill: Pre-Submission Reviewer

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

## Purpose
Run a comprehensive pre-submission review of a draft paper across five dimensions: macro logic, writing details, English grammar, LaTeX/formatting, and figure quality. This is the last review before a submission deadline. It enforces mechanical writing rules, flags banned AI-tone vocabulary and em-dash misuse, and produces a prioritised list of severity-tagged findings with concrete rewrite suggestions.

**Trigger**: Within one week of a submission deadline, or when the user asks to review this paper, audit before submission, check the draft, find issues, or proofread.

**Not for**: Papers still being structured (use idea-evaluator, paper-structure-auditor, or intro-drafter first), or research idea evaluation (use idea-evaluator).

---

## Step 1: Dimension 1 — Macro Logic Review

Check the paper\'s logical throughline (see references/paper-structure-reference.md for full rules):

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Introduction flowchart | All six paragraphs present: Background+Running Example, Limitations, Goal, Challenges, Solution, Contributions | CRITICAL if broken |
| Contributions map to sections | Every contribution bullet maps to a section number | CRITICAL |
| Experiments validate claims | Experiments address the paper\'s main claims, not tangential ones | CRITICAL |
| Running example consistent | Same example threads through Introduction, Methodology, and Experiments | MAJOR |
| Related Work covers necessary prior art | Key baselines and related approaches are discussed | MAJOR |
| Logic First rule | Every sentence has a purpose; every pair of consecutive sentences has a connection | MAJOR (if pervasive) |
| Self-contained rule | Paper readable without external material for basic understanding | MINOR |

---

## Step 2: Dimension 2 — Writing Details Review

Check paragraph-level writing quality:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Topic sentence present | Every paragraph opens with a sentence that states its point | MAJOR (3+ violations) |
| Paragraph transitions | Paragraphs transition smoothly; no orphan paragraphs | MINOR |
| Paragraph length | No paragraph over 10 lines; no paragraph under 2 sentences | MINOR |
| No repetition | No repeated or redundant passages | MINOR (MAJOR if significant) |
| Abstract completeness | Abstract covers: problem, method, result | MAJOR |
| Leading text rule | Every section and subsection opens with a leading sentence that states what the reader will read | MAJOR (3+ violations) |

---

## Step 3: Dimension 3 — English Grammar Review

Check the usual suspects for non-native English authors (see references/writing-quality-reference.md for full rule set):

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Article usage | Singular countable nouns require a/an/the unless generic plural or proper noun | MINOR (MAJOR if pervasive) |
| Subject-verb agreement | Third-person singular subjects take singular verbs | MINOR |
| Tense consistency | Abstract: present for claims, past for experiments. Methodology: present. Experiments: past. Related Work: past | MAJOR |
| Passive voice overuse | Prefer active voice where the actor matters | MINOR |
| Which vs. that | Use that for restrictive clauses; which for non-restrictive clauses set off by commas | MINOR |
| Sentence complexity | One sentence, one main idea. Split long sentences at natural boundaries | MINOR |
| Chinglish patterns | Direct translation idioms, overuse of very, over-hedged statements | MAJOR if pervasive |

---

## Step 4: Dimension 4 — LaTeX/Format Review

Check formatting compliance:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Equation numbering | Contiguous; every numbered equation referenced in text | MINOR |
| Figure/table captions | Present and descriptive (not just Results or Performance) | MAJOR |
| Citation format | Uses correct command with non-breaking tilde (e.g., ResNet\~\\cite{X}) | MINOR |
| Label format | Uses underscores, not spaces or hyphens | MINOR |
| Vector figure format | All figures in vector format (PDF, EPS, SVG), no raster | CRITICAL |
| Page-limit compliance | Paper within page limit for target venue | CRITICAL |

---

## Step 5: Dimension 5 — Figure Quality Review

Apply the universal figure quality audit from sub-skill: figure-quality-auditor. For each figure:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Vector format | PDF/EPS/SVG for diagrams | CRITICAL |
| Font size | Minimum 8pt after scaling | MAJOR |
| Color-blind safety | Color-blind-safe palette with dual encoding | MAJOR |
| Self-contained caption | First sentence states finding; readable without body | MAJOR |
| Honest axis ranges | No truncated axes that exaggerate differences | CRITICAL if deceptive |
| No chartjunk | No 3D effects, drop shadows, or decorative gradients | MINOR |

---

## Step 6: Banned-Vocabulary and Em-Dash Scan

### Em-dash scan

Scan the full paper for the Unicode em-dash character (\u2014). Every occurrence in the body text is a **MAJOR** finding unless it appears in a code sample or preserved quotation.

### Banned AI-tone vocabulary

Scan the full paper for the following terms. Three or more uses of any single term is **MAJOR**. Single uses are **MINOR**.

**Innovation hyperbole**: innovative, pioneering, revolutionary paradigm, transformative framework

**Performance hyperbole**: superior, surpass, excel, remarkable, unprecedented, breakthrough performance

**Contribution-summary markers**: general-purpose, is capable of

**Logical connective markers**: notably, yet, yielding, at its essence

**Overused verbs**: encompass, differentiate, reveal, underscore, surpass, exhibit superior capability, exceed, pave the way for, highlight the potential of

**Overused phrases**: profound challenges, stems from

**Overused adjectives**: rigid, impede

Replace with neutral technical verbs: propose, introduce, design, present, show, demonstrate, report, observe.

### Overclaim scan

Flag unconditional superlatives:
- This method is state-of-the-art without qualification
- Comprehensive experiments as a contribution
- Extensive analysis without naming findings
- We solve the problem of X (usually improves, not solves)
- We are the first to without verification

Each overclaim is **MAJOR**.

---

## Step 7: Section-by-Section Review

For each section, check that content matches the canonical structure:

| Section | Canonical Structure |
|---------|-------------------|
| Abstract | Five-sentence formula: what, why, challenges, how, results |
| Introduction | Six-paragraph flowchart (see Step 1) |
| Problem Formulation | Formal definition, notation table, scope boundaries |
| Framework/Method | Leading sentence per section, module-by-module explanation, running example walkthrough |
| Experiments | Organized by RQ or claim, main table, ablation, case study, limitations |
| Related Work | Organized by theme, comparison table if applicable, not just chronological listing |
| Conclusion | Summary of contributions, limitations, future work |

---

## Step 8: Integrity Gate and Output

Before emitting the review, verify:

1. Every finding quotes specific text (sentence, phrase, figure name); no the Introduction is unclear without a quoted line.
2. Every CRITICAL finding has a concrete fix suggestion, not rewrite entirely.
3. No fabricated quotes: only text actually present in the submitted material.
4. Severity assignments follow the taxonomy; nothing is marked CRITICAL for taste reasons.
5. Dimension 3 (grammar) findings cite the specific grammar rule from references/writing-quality-reference.md.
6. Banned-vocabulary scan is run in full on the entire paper, not sampled.
7. Final score matches the CRITICAL + MAJOR count; a score of 9 or 10 requires zero CRITICAL and at most two MAJOR items.

`
PRE-SUBMISSION REVIEW REPORT

SUMMARY
- CRITICAL: [n]
- MAJOR: [m]
- MINOR: [k]
- Top three fixes first: ...

DIMENSION 1: MACRO LOGIC
| # | Finding | Severity | Suggested Fix |
|---|---------|----------|--------------|
| 1 | ... | CRITICAL/MAJOR/MINOR | ... |

DIMENSION 2: WRITING DETAILS
| # | Finding | Severity | Suggested Fix |
|---|---------|----------|--------------|

DIMENSION 3: ENGLISH GRAMMAR
| # | Finding | Rule | Severity | Suggested Fix |
|---|---------|------|----------|--------------|

DIMENSION 4: LATEX/FORMAT
| # | Finding | Severity | Suggested Fix |
|---|---------|----------|--------------|

DIMENSION 5: FIGURE QUALITY
| # | Finding | Severity | Suggested Fix |
|---|---------|----------|--------------|

BANNED-VOCABULARY AND EM-DASH SCAN
| Term | Count | Severity | Location |
|------|-------|----------|----------|

SECTION-BY-SECTION NOTES
| Section | Key Finding | Severity |
|---------|-------------|----------|

INTEGRITY GATE RESULT
- Gate 1-7: [pass/fail]

FINAL SCORE (1-10): [score]
SUBMISSION RECOMMENDATION: [Ready to submit / Needs 1-2 days more work / Needs major revision before submission]
`
