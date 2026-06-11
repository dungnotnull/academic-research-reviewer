# Reference: Paper Structure and Logic Chain

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

Used by: sub-skill paper-structure-auditor.md, sub-skill pre-submission-reviewer.md

---

## The Introduction Flowchart

Every well-structured Introduction follows a six-paragraph flowchart. This is the logical skeleton that reviewers trace in under 60 seconds to decide whether the paper is worth reading in detail.

### Paragraph 1: Background and Motivation
- **Purpose**: Establish why the problem matters in the real world. Introduce the running example.
- **Common failure**: Generic motivation without a concrete example; no running example.

### Paragraph 2: Limitations of Existing Work
- **Purpose**: At most three specific limitations, each framed as prior work X does not handle Y.
- **Common failure**: Vague limitations (current methods are limited); more than three; limitations not cited to specific prior work.

### Paragraph 3: Problem Essence and Our Goal
- **Purpose**: State the core problem and the paper\'s goal. Make hard constraints explicit.
- **In Technique papers**: This is a short bridge to the key idea.
- **In New Problem/Setting papers**: This IS the contribution; the goal carries the narrative weight.
- **Common failure**: Goal not stated in one quotable sentence; hard constraints left implicit.

### Paragraph 4: Key Challenges
- **Purpose**: At most three challenges, each explaining why a naive extension of prior work fails.
- **Common failure**: Challenges are invented to justify modules rather than derived from the idea; more than three challenges.

### Paragraph 5: Solution Overview
- **Purpose**: Each module in the solution addresses one challenge. The mapping is one-to-one.
- **Common failure**: Modules do not map to challenges; running example not referenced.

### Paragraph 6: Contributions
- **Purpose**: Three or four numbered bullets, each mapping to a section reference.
- **Common failure**: Vague language (extensive experiments, thorough analysis); contributions not mapped to sections.

---

## Contribution Alignment Rules

Strong contributions follow specific patterns:

### Strong patterns
- Novel method X achieves Y (Section 3), validated by Z (Section 5)
- We identify problem P and propose framework F to address it (Sections 3–4), achieving R (Section 5)
- We release benchmark B with construction pipeline P (Section 3) and evaluation framework E (Section 4), revealing finding F (Section 5)

### Anti-patterns (flag as MAJOR)
- Extensive experiments as a standalone contribution without naming what was found
- Thorough analysis without specifying the analysis
- Comprehensive evaluation that is expected, not a contribution
- We are the first to without verification

### One-to-one mapping rule
Every contribution must map to:
1. A challenge in Paragraph 4
2. A module in Paragraph 5
3. A specific section number

Any break in this mapping is a **CRITICAL** structural flaw.

---

## Running Example Rules

The running example introduced in Introduction Paragraph 1 must reappear:
- **In the Methodology**: as a walkthrough of how the method handles it
- **In the Experiments**: as a case study or example in an analysis figure
- **Optionally in the Conclusion**: as a closing reference

A running example that appears only in the Introduction signals that the author did not structure the narrative around a single concrete anchor; reviewers struggle to follow the paper\'s story.

---

## Logic First Rule

Every sentence has a purpose. Every two consecutive sentences have a connection. Every claim carries evidence. Every critique cites a ground.

When reviewing a paragraph, ask for each sentence: what is this sentence trying to do? If the answer is vague, the sentence is a candidate for cutting or rewriting. When reviewing two consecutive sentences, ask: how does sentence 2 advance the point made by sentence 1? If the link is not apparent, a transitional phrase or a restructure is needed.

Logic First is the highest-priority writing rule. A paper can recover from many writing weaknesses if its logic is airtight; strong prose cannot compensate for broken logic.

---

## Self-Contained Rule

The paper should be readable without referencing external material for basic understanding. A reader without access to prior work should be able to follow the paper\'s contribution; external citations are for context and credit, not for load-bearing content.

Checks:
- Every abbreviation defined on first use
- Every symbol defined on first use
- Every cited method explained in one sentence before use
- Figure captions readable without the body text

---

## Leading Text Rule

Every framework section, every subsection, every paragraph should begin with a leading sentence that says what the reader is about to read. The leading text:
- States the goal of the upcoming content
- Previews the structure (if the section or paragraph has internal structure)
- Connects to what came before

A paper without leading texts reads as a succession of claims without context.

---

## Paragraph Discipline

Each paragraph:
- Opens with a topic sentence that states the paragraph\'s point
- Contains 3–8 sentences; significantly more usually indicates the paragraph is trying to cover two topics
- Closes with a sentence that either concludes the point or bridges to the next paragraph
- Contains only one topic; do not mix unrelated points

### Common paragraph failures
- No topic sentence; the point only emerges in the middle
- Topic sentence buried; the reader must infer the point
- Too long; the paragraph covers two topics that should be split
- Too short; a two-sentence paragraph rarely earns its own line break

---

## Section-Level Consistency

Beyond the paragraph level, sections are expected to follow the framework laid out in the Introduction:
- Methodology sections mention the module names introduced in the Introduction
- Experiments evaluate the claims made in the Contributions
- Related Work is consistent with the Limitations cited in the Introduction

Inconsistency between sections is among the most common review findings.

---

## Failure Patterns Summary

| Pattern | Detection | Severity |
|---------|-----------|----------|
| Broken flowchart (Introduction) | One of the six paragraphs missing | CRITICAL |
| Orphan contribution | Contribution has no section | CRITICAL |
| Running example abandoned after Introduction | Search Methodology and Experiments for the example; not found | MAJOR |
| Leading text missing | A section or subsection opens with a dense paragraph | MAJOR |
| Topic sentence absent | Random paragraph sampled; the point is not in the first sentence | MAJOR |
| Module name mismatch | Methodology subsection titles differ from Introduction module names | MAJOR |
| Related Work contradicts Limitations | Methods criticised in Introduction appear without critique in Related Work | MAJOR |
| Paragraph over 10 lines | Length check | MINOR |
| Paragraph under 2 sentences | Length check | MINOR |

---

## Paper-Type Positioning

### Technique Paper
- Main contribution: new method or mechanism solving an existing problem
- Narrative axis: Key Idea / Mechanism
- Paragraph 3 weight: short bridge
- Canonical Figure 1: Method framework diagram

### New Problem/Setting Paper
- Main contribution: new problem formulation
- Narrative axis: Goal / Problem Formulation
- Paragraph 3 weight: load-bearing (this IS the contribution)
- Canonical Figure 1: Running example + pipeline diagram

### Benchmark/Evaluation Paper
- Main contribution: new evaluation dimension or dataset
- Narrative axis: Evaluation Gap and Benchmark Design Rationale
- Heaviest sections: Construction Pipeline + Evaluation Framework
- Canonical Figure 1: Running example + pipeline diagram
- Five pillars: Research Gap, Construction Pipeline, Evaluation Framework, Empirical Findings, Companion Method (optional)
