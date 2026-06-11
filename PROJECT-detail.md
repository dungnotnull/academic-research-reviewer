# PROJECT-detail.md — Academic Research Reviewer

## 1. Problem Statement

### The Gap

Researchers — especially graduate students — have limited access to rigorous, honest pre-submission review. Options available:
- **Advisor feedback**: Often constrained by relationship dynamics, time, or domain expertise gaps
- **Peer feedback**: Inconsistent; reviewers often lack the checklist to be comprehensive
- **Paid editing services**: Focus on language, not scientific rigor
- **Formal peer review**: Only after submission; rejection wastes months

**Result**: Papers and theses are submitted with preventable flaws that lead to rejection, revision cycles, or — worse — pass with flaws that undermine the research's validity.

### Why AI is Uniquely Suited

Academic review requires:
- **Comprehensive knowledge** of methodology across disciplines
- **Statistical literacy** to assess analysis choices
- **Pattern recognition** for common flaws (overclaiming causation, missing effect sizes)
- **Memory of standards** (APA 7, SEM thresholds, IRB requirements)
- **Logical analysis** of argument coherence
- **Consistent application** without fatigue or bias toward the author

No single human reviewer has all of these in depth across all fields. An AI reviewer can apply all consistently.

---

## 2. Design Philosophy

### Strict, Not Cruel
The review is rigorous because leniency does the researcher a disservice. A paper that passes a soft review only to fail journal peer review has cost the researcher months. Better to know now.

### Evidence-Based, Not Opinion-Based
Every issue must be grounded in: (a) a specific location in the paper, (b) a specific standard it violates, (c) the consequence of the violation. No issue can be stated as a vague preference.

### Actionable, Not Just Critical
Every CRITICAL and MAJOR issue includes a fix direction. The reviewer's job is not just to find fault but to help the researcher understand how to correct it.

### Calibrated by Level
PhD standards are higher than Master's. The same methodology section would score differently depending on declared level. Field conventions are also respected (qualitative social science vs. clinical medicine have very different standards).

---

## 3. Phase Architecture

### Phase Data Flow

```
Input Paper
    │
    ▼
Phase 1: INITIAL TRIAGE
    │ → Submission Profile Card
    │ → Structural completeness check
    │ → Abstract quality score
    │
    ▼
Phase 2: RESEARCH PROBLEM (D1)
    │ → Problem statement quality
    │ → RQ/hypothesis evaluation
    │ → Novelty assessment
    │
    ▼
Phase 3: LITERATURE REVIEW (D2)
    │ → Coverage assessment
    │ → Critical depth
    │ → Gap identification
    │ → Framework integration
    │
    ▼
Phase 4: METHODOLOGY (D3+D4)
    │ → Design alignment
    │ → Sampling audit
    │ → Measurement audit
    │ → Validity/trustworthiness
    │
    ▼
Phase 5: DATA & ANALYSIS (D5)
    │ → Data quality
    │ → Statistical/qualitative rigor
    │ → Assumption testing
    │ → Reporting completeness
    │
    ▼
Phase 6: ARGUMENTATION (D6+D7+D9)
    │ → Results quality
    │ → Discussion depth
    │ → Logic coherence
    │ → Writing quality
    │
    ▼
Phase 7: CONTRIBUTION & ETHICS (D8+D10)
    │ → Conclusion quality
    │ → Contribution assessment
    │ → Ethics compliance
    │ → Research integrity
    │
    ▼
Phase 8: SYNTHESIS & VERDICT
    → Weighted score calculation
    → Score cap application
    → Master issue register
    → 5 output documents
```

### Issue Tracking Across Phases

Each issue receives a sequential ID: `CRITICAL-001`, `MAJOR-003`, etc.
These IDs cross-reference across all 5 output documents for traceability.

---

## 4. Scoring System Design

### Weighted Scoring Rationale

Methodology receives the highest weight (20%) because:
- A flawed methodology invalidates all findings regardless of everything else
- It is the most common source of fatal flaws in student research
- It cannot be fully "fixed" — it affects what conclusions can be drawn

Literature Review receives higher weight for Master's (14% vs. 12%) because:
- Master's students are expected to demonstrate literature mastery
- A strong LR is more achievable and expected at this stage

Ethics receives a low weight (2%) because:
- Ethics is binary: compliant or non-compliant
- Non-compliance triggers an automatic score cap (not just low score)
- Compliant ethics deserves credit but isn't the primary intellectual contribution

### Score Cap Logic

Score caps exist because some violations change the fundamental nature of the work:
- No IRB for human subjects → the study should not have been conducted
- Data fabrication → the paper is fraudulent
- Causal claims from correlational design → central finding is invalid

These cannot be compensated by excellence in other dimensions.

---

## 5. Sub-Skill Design Specifications

### Phase 1: Initial Triage
**Goal**: Establish what we're reviewing before we review it.
**Output**: Submission Profile Card + structural issues list
**Key decisions**:
- What level standards apply?
- Are all required sections present?
- Is the abstract coherent?
- What are the immediate red flags?

### Phase 2: Research Problem Reviewer
**Goal**: Is this a well-formulated, significant, novel problem?
**Key checks**: FINER criteria, novelty verification, construct clarity
**Hardest judgment**: Whether a PhD contribution is genuine vs. incremental
**Common failures**: Causal claims in RQ, gap not evidence-based, no RQ stated

### Phase 3: Literature Review Auditor
**Goal**: Does the author understand and engage with the field?
**Key checks**: Coverage (temporal + breadth), critical depth, gap derivation
**Hardest judgment**: What counts as "sufficient" coverage varies by field
**Common failures**: Descriptive (not critical) review, gap asserted not demonstrated

### Phase 4: Methodology Deep Audit
**Goal**: Can the design actually answer the RQs? Was it executed correctly?
**Key checks**: Design-RQ alignment, sampling validity, instrument quality, assumptions
**Hardest judgment**: When is N "sufficient"? When is qualitative sample "adequate"?
**Common failures**: Cross-sectional causal claims, no power analysis, no assumption testing

### Phase 5: Data & Analysis Auditor
**Goal**: Are the analyses appropriate, correct, and completely reported?
**Key checks**: Statistical test selection, assumption violations, effect sizes, reporting standards
**Hardest judgment**: Detecting p-hacking from results alone
**Common failures**: Missing effect sizes, multiple comparisons not corrected, no assumption testing

### Phase 6: Argumentation & Writing Auditor
**Goal**: Is the intellectual argument coherent? Is the writing of appropriate quality?
**Key checks**: Logic chain, discussion depth, writing register, structural coherence
**Hardest judgment**: Separating "bad writing" from "unclear thinking"
**Common failures**: Restatement instead of interpretation, causal language in discussion

### Phase 7: Contribution & Ethics Auditor
**Goal**: Is the contribution genuine and documented? Is the research ethical?
**Key checks**: Contribution type and significance, IRB, data integrity signals
**Hardest judgment**: PhD contribution threshold is subjective
**Common failures**: No contribution for PhD, no IRB mention, contribution overclaiming

### Phase 8: Synthesis & Verdict
**Goal**: Integrate all findings into actionable, formatted outputs
**Key decisions**: Apply score caps, determine final verdict, generate all 5 documents
**Quality control**: All issue IDs must be consistent across documents

---

## 5b. Supplementary Sub-Skill Design (v1.1.0)

These four sub-skills are invoked on demand rather than as part of the 8-phase harness. They are adapted from and inspired by the [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) project.

### Phase S1: Idea Evaluator
**Goal**: Evaluate a research idea before significant time is invested.
**Key checks**: 5-dimension scoring (Higher/Faster/Stronger/Cheaper/Broader), fatal-flaws audit (10 canonical flaws), lifecycle-capability matching, paradigm-shift probe, feasibility check
**Output**: Idea Evaluation Report with verdict (Strong Accept / Accept with Revisions / Reject and Pivot)
**When to use**: When user submits a research idea, proposal, or asks for feasibility/novelty assessment

### Phase S2: Paper Structure Auditor
**Goal**: Audit the logical structure of a completed or draft paper.
**Key checks**: Introduction flowchart (6-paragraph model), challenge-module-contribution alignment, running example consistency, section-level consistency, paragraph discipline, benchmark five-pillar audit
**Output**: Paper Structure Audit Report with severity-tagged findings
**When to use**: When user asks to check paper structure, verify logic chain, or audit contribution alignment

### Phase S3: Figure Quality Auditor
**Goal**: Audit the quality of figures and visualizations against top-venue standards.
**Key checks**: Universal figure quality rules (vector format, font size, color-blind safety, self-contained captions, honest axes, no chartjunk), type-specific audits (motivated example, solution overview, experimental results), caption quality
**Output**: Figure Quality Audit Report with inventory and severity-tagged findings
**When to use**: When user asks to check figure quality, audit visualizations, or review charts for submission readiness

### Phase S4: Pre-Submission Reviewer
**Goal**: Run a comprehensive pre-submission review across 5 dimensions.
**Key checks**: Macro logic (Introduction flowchart, contribution mapping, running example), writing details (topic sentences, paragraph discipline), English grammar (articles, tense, which/that, Chinglish patterns), LaTeX/format (equation numbering, citation format, page limits), figure quality (vector, font size, color-blind safety), banned-vocabulary and em-dash scan
**Output**: Pre-Submission Review Report with 5-dimension findings and final score
**When to use**: Within one week of a submission deadline, or when user asks to audit before submission

---

## 6. Script Design

### analyze_paper.py
**Purpose**: Automated pre-screening before AI review
**Input**: Plain text of paper (.txt)
**Output**: JSON with structural analysis + flags
**Key analyses**:
- Section detection (regex-based)
- Citation counting and currency analysis
- RQ/hypothesis detection
- Statistical content inventory
- Problematic language flagging
- Ethics keyword detection
- Readability metrics
- P-hacking signal detection

### generate_review.py
**Purpose**: Score calculation and document generation
**Input**: Scores JSON (from AI agent) + metadata
**Output**: 5 formatted Markdown documents
**Key features**:
- Weighted score computation (PhD and Master's weights)
- Score cap application
- Visual score bars
- Issue registry with cross-references
- Template generation for AI completion

---

## 7. Reference Architecture

### academic-standards.md
Canonical numerical thresholds that all phases reference:
- Statistical reporting formats (APA 7)
- SEM/CFA fit index thresholds
- Reliability coefficient benchmarks
- Effect size interpretation tables
- Sample size guidelines
- Evidence hierarchy
- Ethics compliance requirements

### field-specific-standards.md
Discipline adjustments that override or supplement general standards:
- Methodology expectations by field
- Citation currency norms by field
- Contribution type expectations by field
- Field-specific reporting standards (CONSORT, PRISMA, STROBE)

### worked-example.md
Full review of a realistic flawed paper showing:
- Expected output format at each phase
- How issues are numbered and described
- What the final scorecard looks like
- Teaching points for each common failure

---

## 8. Checklist Design

### masters-thesis-checklist.md
- 10 sections, ~80 checklist items
- Binary pass/fail/partial/NA
- Calibrated to Master's level expectations
- Includes verdict guide

### phd-dissertation-checklist.md
- 11 sections, ~110 checklist items
- Includes Theoretical Framework as separate section
- Originality checklist (6 questions — all No = reject)
- Automatic fail conditions
- Committee verdict guide

---

## 9. Quality Standards for the Review Itself

The review output must:
1. **Be specific**: Every issue cites section, paragraph, or specific text
2. **Be graduated**: Use the 4-level severity system consistently
3. **Be constructive**: Every CRITICAL/MAJOR issue includes a fix direction
4. **Be complete**: All 10 dimensions scored, all 5 documents generated
5. **Be consistent**: Issue IDs cross-reference correctly across documents
6. **Be appropriate**: Standards calibrated to declared level and field

---

## 10. Limitations

- **Cannot verify claims about the literature**: Cannot independently confirm if a gap truly exists or if cited papers say what the author claims
- **Cannot run statistical reanalysis**: Cannot verify correctness of statistical outputs
- **Cannot detect plagiarism**: Can flag stylistic signals but cannot check against databases
- **Subjectivity in contribution assessment**: PhD contribution threshold has unavoidable judgment component
- **Language limitations**: More accurate for English-language papers; may miss nuance in non-native writing
- **Partial submissions**: Cannot fully assess without complete text; flags appropriately
