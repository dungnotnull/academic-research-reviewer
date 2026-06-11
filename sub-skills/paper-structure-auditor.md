# Sub-Skill: Paper Structure Auditor

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

## Purpose
Audit the logical structure of a completed or draft paper. This phase checks whether the Introduction flowchart is intact, whether contributions map one-to-one to methodology modules and experiments, whether challenges map to solutions, and whether the overall logic chain is self-consistent. It covers both Technique papers and Benchmark/Evaluation papers.

**Trigger**: User asks to check paper structure, verify logic chain, audit contribution alignment, or when the paper feels incoherent despite good individual sections.

**Not for**: Evaluating research ideas (use idea-evaluator), reviewing grammar and formatting (use pre-submission-reviewer), or auditing figure quality (use figure-quality-auditor).

---

## Step 1: Paper-Type Positioning

Determine the paper type, which determines the audit criteria:

| Type | Narrative Axis | Heaviest Section | Figure 1 |
|------|---------------|-----------------|----------|
| **Technique Paper** | Key Idea or Mechanism | Methodology | Method framework diagram |
| **New Problem/Setting Paper** | Evaluation Gap or Problem Formulation | Problem definition + Pipeline | Running example + pipeline diagram |
| **Benchmark Paper** | Evaluation Gap and Benchmark Design Rationale | Construction Pipeline + Evaluation Framework | Running example + pipeline diagram |

If the paper type is unclear or mixed, flag this as a **MAJOR** issue: reviewers will impose their own framing if the author does not provide one.

---

## Step 2: Introduction Flowchart Audit

Every well-structured Introduction follows a six-paragraph flowchart (see references/paper-structure-reference.md for details):

1. **Background and Motivation** — Running example. Why the problem matters in the real world.
2. **Limitations of Existing Work** — At most three, each specific and cited. Each framed as prior work X does not handle Y.
3. **Problem Essence and Our Goal** — Hard constraints explicit. In Technique papers, a short bridge; in New Problem papers, the contribution itself.
4. **Key Challenges** — At most three, each explaining why naive extension of prior work fails.
5. **Solution Overview** — Each module addresses a challenge. One-to-one mapping with Paragraph 4.
6. **Contributions** — Three or four numbered bullets. Each maps to a section reference.

Check each paragraph:

| Check | Severity if Failed |
|-------|-------------------|
| Paragraph 1 missing running example | MAJOR |
| Paragraph 2 has more than 3 limitations | MINOR (MAJOR if vague or uncited) |
| Paragraph 3 does not state the goal explicitly | MAJOR |
| Paragraph 4 has more than 3 challenges | MINOR (MAJOR if challenges do not arise from the key idea) |
| Paragraph 5 modules do not map to Paragraph 4 challenges | CRITICAL |
| Paragraph 6 contributions are vague (extensive experiments without specificity) | MAJOR |
| Paragraph 6 contributions do not map to sections | CRITICAL |

---

## Step 3: Challenge-Module-Contributions Alignment

This is the most important structural check. Verify the one-to-one-to-one chain:

**Limitations → Challenges → Modules → Contributions → Sections**

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Limitations → Key Idea | Does the key idea or goal address the stated limitations? | CRITICAL if broken |
| Key Idea → Challenges | Do the challenges arise naturally from implementing the key idea? | CRITICAL if invented |
| Challenges → Methodology | Does each methodology module address one challenge? | CRITICAL if broken |
| Methodology → Contributions | Do the contributions cover each module or experimental result? | CRITICAL if broken |
| Contributions → Sections | Does each contribution map to a specific section number? | MAJOR if missing |

Every break in this chain is a **CRITICAL** structural flaw that reviewers will flag immediately.

---

## Step 4: Running Example Consistency Check

The running example introduced in Paragraph 1 of the Introduction should reappear:

- In the **Methodology** as a walkthrough of how the method handles it
- In the **Experiments** as a case study or example in an analysis figure
- Optionally in the **Conclusion** as a closing reference

| Check | Severity if Failed |
|-------|-------------------|
| Running example only appears in Introduction | MAJOR |
| Running example in Methodology but not in Experiments | MINOR |
| No running example at all | CRITICAL (for Technique/Benchmark papers) |

---

## Step 5: Section-Level Consistency

Check that the paper\'s sections are internally consistent:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Module name matching | Methodology subsection titles match the module names from Introduction Paragraph 5 | MAJOR |
| Related Work consistency | Methods criticised in Introduction Limitations appear without critique in Related Work | MAJOR |
| Experiment-claim alignment | Every contribution in Introduction Paragraph 6 has a corresponding experiment that validates it | CRITICAL |
| Leading text rule | Every section and subsection opens with a leading sentence that states what the reader will read | MAJOR |
| Self-contained rule | Paper readable without external material for basic understanding | MINOR |

---

## Step 6: Paragraph Discipline Check

Sample 5–10 paragraphs across the paper and verify:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Topic sentence present | Every paragraph opens with a sentence that states its point | MAJOR (3+ violations) |
| Paragraph length | No paragraph over 10 lines; no paragraph under 2 sentences | MINOR |
| Single topic per paragraph | Each paragraph covers only one topic | MINOR |
| Smooth transitions | Consecutive paragraphs have logical connections | MINOR (MAJOR if pervasive) |

---

## Step 7: Benchmark Paper Five-Pillar Audit (if applicable)

For Benchmark/Evaluation papers, additionally check:

| Pillar | Required Content | Severity if Missing |
|--------|-----------------|---------------------|
| Research Gap | Which evaluation dimension does existing work miss? Grounded in a concrete failure case? | CRITICAL if absent |
| Construction Pipeline | Principled, scalable, reproducible data construction? | CRITICAL if absent |
| Evaluation Framework | Beyond a single overall score: difficulty tiers, error taxonomy, per-dimension rubrics? | MAJOR if absent |
| Empirical Findings | Bolded Finding X statements that are actionable for future research? | MAJOR if absent |
| Companion Method (optional) | A specialized model tuned for this benchmark? | SUGGESTION |

---

## Step 8: Output

`
PAPER STRUCTURE AUDIT REPORT

1. PAPER TYPE
   - Type: [Technique / New Problem / Benchmark]
   - Narrative axis: [Key Idea / Goal / Evaluation Gap]

2. INTRODUCTION FLOWCHART AUDIT
   | Paragraph | Status | Issues |
   |-----------|--------|--------|
   | 1. Background + Running Example | Pass/Fail | ... |
   | 2. Limitations (max 3) | Pass/Fail | ... |
   | 3. Problem Essence + Goal | Pass/Fail | ... |
   | 4. Key Challenges (max 3) | Pass/Fail | ... |
   | 5. Solution Overview | Pass/Fail | ... |
   | 6. Contributions | Pass/Fail | ... |

3. CHAIN ALIGNMENT
   - Limitations → Key Idea: [pass/fail]
   - Key Idea → Challenges: [pass/fail]
   - Challenges → Methodology: [pass/fail]
   - Methodology → Contributions: [pass/fail]
   - Contributions → Sections: [pass/fail]

4. RUNNING EXAMPLE CONSISTENCY
   - Introduction: [present/absent]
   - Methodology: [present/absent]
   - Experiments: [present/absent]
   - Conclusion: [present/absent]

5. SECTION-LEVEL CONSISTENCY
   | Check | Status |
   |-------|--------|
   | Module name matching | ... |
   | Related Work consistency | ... |
   | Experiment-claim alignment | ... |
   | Leading text rule | ... |
   | Self-contained rule | ... |

6. PARAGRAPH DISCIPLINE
   - Topic sentence violations: [n]
   - Paragraph length violations: [n]
   - Single-topic violations: [n]
   - Transition issues: [n]

7. BENCHMARK FIVE-PILLAR AUDIT (if applicable)
   | Pillar | Covered | Content |
   |--------|---------|---------|
   | Research Gap | Y/N | ... |
   | Construction Pipeline | Y/N | ... |
   | Evaluation Framework | Y/N | ... |
   | Empirical Findings | Y/N | ... |
   | Companion Method | Y/N/NA | ... |

8. SEVERITY SUMMARY
   - CRITICAL: [n]
   - MAJOR: [n]
   - MINOR: [n]
   - SUGGESTION: [n]
   - Top three structural fixes: ...
`
