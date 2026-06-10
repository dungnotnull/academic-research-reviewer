# Sub-Skill: Contribution & Ethics Auditor

## Purpose
Evaluate the genuine academic contribution of the work and audit research integrity and ethical compliance. A study may be technically sound but still fail if its contribution is marginal or if ethical issues undermine its legitimacy.

---

## Dimension 8 & 10: Conclusions, Contributions & Ethics (7% combined)

---

## Step 1: Conclusions Quality Audit (Dimension 8)

### 1.1 Conclusion Structure Requirements

A complete conclusion chapter/section must contain:

| Element | Required for PhD | Required for Master's |
|---------|-----------------|----------------------|
| Summary of key findings | ✅ | ✅ |
| Theoretical contributions | ✅ | ✅ |
| Practical implications | ✅ (where applicable) | ✅ (where applicable) |
| Limitations (summary) | ✅ | ✅ |
| Future research directions | ✅ | ✅ |
| Final synthesizing statement | ✅ | ✅ |

**Missing elements:**
- No future research directions → 🟡 MINOR
- No practical implications (when applicable) → 🟡 MINOR
- No limitations in conclusion → 🟡 MINOR
- No theoretical contribution articulated → 🟠 MAJOR (PhD: 🔴 CRITICAL)

### 1.2 Contribution Alignment Check

The stated contributions must:
- [ ] Be **directly supported** by the findings in Results/Discussion
- [ ] Not exceed what the study actually found
- [ ] Be consistent with the stated RQs (if you didn't ask it, you didn't study it)
- [ ] Differentiate from existing contributions in the literature

**Contribution inflation flags:**

| Inflation Type | Example | Severity |
|---------------|---------|----------|
| Scope creep | Study of N=50 students → "implications for all educational systems globally" | 🔴 CRITICAL |
| Causation from correlation | "This study proves X causes Y" | 🔴 CRITICAL |
| Novelty inflation | Claims "first ever study" without exhaustive literature search | 🟠 MAJOR |
| Theory contribution without theoretical analysis | Claims to "extend theory" but only applies it | 🟠 MAJOR |
| Practical implications without evidence basis | "Policymakers should change X" — based on N=20 interviews | 🟡 MINOR |

### 1.3 Future Research Quality

Future research recommendations must be:
- **Specific**: "Future research should examine X in Y population using Z method"
- **Grounded**: Derive logically from study limitations or unexpected findings
- **Not circular**: "Future research should replicate this study" without saying why

**Weak future research patterns:**
- "Future research should study this more" → 🟡 MINOR
- Future directions do not connect to current limitations → 🟡 MINOR
- Only recommends extending sample size → Missed opportunity for deeper thinking

---

## Step 2: Original Contribution Assessment

### 2.1 PhD-Level Contribution Standard

The work must make an **original, significant contribution to knowledge**. Assess against:

**Type A: Theoretical Contribution**
- Does the study develop, extend, or challenge existing theory?
- Is the theoretical move clearly articulated?
- Is the theoretical implication non-trivial?

*Score: 0 (none) → 1 (minor) → 2 (moderate) → 3 (significant)*

**Type B: Empirical Contribution**
- Does the study provide new empirical evidence that advances the field?
- Is the context/population/phenomenon genuinely understudied?
- Does the evidence resolve, complicate, or extend existing empirical debates?

*Score: 0 (none) → 1 (minor) → 2 (moderate) → 3 (significant)*

**Type C: Methodological Contribution**
- Does the study introduce or refine methods?
- Does it apply an established method in a genuinely novel way?
- Does it develop or validate a new instrument?

*Score: 0 (none) → 1 (minor) → 2 (moderate) → 3 (significant)*

**Type D: Practical/Applied Contribution**
- Does the study solve a real-world problem?
- Are the implications actionable and evidence-based?
- Is there a clear pathway from findings to practice?

*Score: 0 (none) → 1 (minor) → 2 (moderate) → 3 (significant)*

**PhD minimum threshold**: Total contribution score ≥ 6/12 (at least one Type at "moderate")
**If total ≤ 4**: → 🔴 CRITICAL — contribution insufficient for doctoral level

### 2.2 Master's-Level Contribution Standard

Acceptable contributions for Master's:
- Application of established method to new context (with justified rationale)
- Comparative study revealing new patterns
- Systematic review of a scoped literature body
- Development of a practical framework with empirical grounding
- Replication with extension in local/applied context

**Master's minimum threshold**: At least one genuine contribution identifiable
**If no identifiable contribution**: → 🔴 CRITICAL

---

## Step 3: Research Ethics Audit (Dimension 10)

### 3.1 Ethical Approval and Consent

**Human subjects research — mandatory:**
- [ ] Institutional Review Board (IRB) or Ethics Committee approval stated
- [ ] Approval number/reference cited
- [ ] Informed consent process described
- [ ] Anonymity/confidentiality measures described
- [ ] Right to withdraw described
- [ ] Data storage and protection described

**Missing ethical elements:**

| Issue | Severity |
|-------|----------|
| No ethics approval mentioned (human subjects) | 🔴 CRITICAL |
| Ethics approval mentioned but not detailed | 🟡 MINOR |
| No informed consent described | 🔴 CRITICAL |
| Participant anonymity method not described | 🟠 MAJOR |
| Vulnerable populations without extra safeguards described | 🔴 CRITICAL |

**Vulnerable population definition:**
Children, prisoners, pregnant women, cognitively impaired, economically disadvantaged, terminally ill, students (power relationship with researcher).

### 3.2 Data Integrity and Reproducibility

- [ ] Data availability statement present (or explained why not)
- [ ] Analysis code/syntax available (or explained why not)
- [ ] Raw data accessible for replication (or justified restriction)
- [ ] No evidence of data fabrication/manipulation (inconsistent statistics are a flag)
- [ ] Statistical inconsistencies checked

**Statistical inconsistency detection (GRIM / SPRITE tests for integer data):**
- Mean and N combinations that are mathematically impossible
- Standard deviations incompatible with possible data distributions
- Reported percentages inconsistent with N

**Data integrity flags:**

| Issue | Severity |
|-------|----------|
| Data not available and no explanation | 🟡 MINOR |
| Reported statistics mathematically impossible | 🔴 CRITICAL |
| Results too clean (suspiciously round numbers, no variance) | 🟠 MAJOR |
| p-values uniformly just below threshold (p-hacking signal) | 🔴 CRITICAL |

### 3.3 P-Hacking and Questionable Research Practices (QRP) Detection

**P-hacking indicators:**
- All reported p-values are between 0.01 and 0.049 (suspicious clustering)
- No non-significant findings reported
- Multiple outcomes tested, only significant ones reported
- Post-hoc subgroup analyses without pre-registration
- Stopping data collection when p < 0.05 reached

**HARKing (Hypothesizing After Results Known) indicators:**
- Hypotheses phrased in past tense in introduction
- Hypothesis precisely mirrors result with no theoretical derivation
- Exploratory analysis presented as confirmatory

**Selective reporting:**
- Study registration exists but reported outcomes differ from registered outcomes → 🔴 CRITICAL
- Registered outcomes omitted from paper → 🔴 CRITICAL

### 3.4 Authorship and Conflict of Interest

- [ ] Author contributions described (CRediT taxonomy preferred)
- [ ] Funding sources disclosed
- [ ] Conflicts of interest declared (or explicitly stated "none")
- [ ] No ghost authorship signals (paper has features inconsistent with stated author expertise)

**Authorship issues:**

| Issue | Severity |
|-------|----------|
| Funding source not disclosed | 🟡 MINOR |
| Conflict of interest not addressed | 🟡 MINOR |
| Industry-funded study with exclusively favorable results | 🟠 MAJOR |

### 3.5 Plagiarism and Intellectual Integrity

- [ ] All direct quotes attributed and formatted correctly
- [ ] No self-plagiarism from previous publications without disclosure
- [ ] Paraphrasing is genuine restatement, not slightly altered copying
- [ ] Ideas from other authors attributed correctly

**Plagiarism indicators in text:**
- Abrupt register changes mid-paragraph (different writing style)
- Inconsistent terminology that suddenly aligns with a specific cited paper
- Unusual sophistication for the apparent level of the author
- Formatting artifacts (different fonts, spacing) from copy-paste

Note: AI cannot confirm plagiarism; flag indicators for human/tool verification.

---

## Phase 7 Scoring Rubric

| Sub-dimension | Max Score | Your Score |
|--------------|-----------|------------|
| Conclusion completeness and quality | 2.0 | |
| Contribution assessment (type and significance) | 3.0 | |
| Ethical compliance and approval | 2.5 | |
| Data integrity and QRP absence | 2.0 | |
| Authorship and disclosure | 0.5 | |
| **TOTAL** | **10** | |

---

## Phase 7 Output
List all issues with severity and specific evidence. Ethical CRITICAL issues must be flagged prominently — they can disqualify a study regardless of scientific quality. Present Phase Summary before proceeding to Phase 8 (Synthesis).
