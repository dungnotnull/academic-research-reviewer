# Reference: Research Idea Fatal Flaws

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

Used by: sub-skill idea-evaluator.md (Phase: Idea Evaluation)

---

## What Counts as Fatal

A fatal flaw is a problem that, if left unaddressed, causes rejection from a top venue regardless of how well the rest of the paper is executed. The bar is deliberately high: not every weakness is fatal. A fatal flaw has three signatures:

1. **Observable in the idea description** — not only discovered during experiments
2. **Not fixable by stronger baselines or better writing alone** — it requires a fundamental rethinking
3. **Reviewers will flag it in the first review round** — it is not a niche concern

The canonical count is at most two fatal flaws per idea. If the list exceeds two, the idea\'s direction itself is wrong and a pivot is required.

---

## Ten Canonical Fatal Flaws

### F1: No Novelty vs. Closest Prior Work
The idea replicates or barely varies a published baseline in the same subfield. Reviewers frame this as dominated by prior work X.

**Detection**: Ask what does this idea add over the single closest prior work? If the student cannot name a specific contribution in one sentence, or the contribution is we use a bigger model or we combine two existing methods, this is F1.

**Defense**: Position against the closest prior work in one sentence. Name a specific axis on which the new idea dominates.

### F2: Wrong Venue Fit
The idea\'s contribution matches a different venue. A systems contribution submitted to ICML is often rejected even if the work is strong; a theory contribution submitted to VLDB meets the same fate.

**Detection**: What is the target venue, and what are the top three papers from that venue\'s most recent edition? If the idea\'s contribution type does not appear in those three papers, flag F2.

**Defense**: Either switch the venue target to match the contribution type, or reshape the contribution to fit the original venue.

### F3: Baseline Is Not the Real Baseline
The chosen baseline is weak or outdated. Beating a 2023 baseline in 2026 convinces no one; reviewers demand the current year\'s SOTA.

**Detection**: What is the strongest public result on the target benchmark as of the most recent three months? If the student\'s baseline is more than 12 months old or does not cite a recent result, flag F3.

**Defense**: Identify the latest SOTA and add it as the primary baseline. If unavailable, document the recency cutoff and justify.

### F4: No Compelling Motivation
The idea\'s usefulness in the real world is unclear. The paper cannot answer who cares and why now; reviewers call this not motivated.

**Detection**: If this problem were solved tomorrow, who would benefit, and how much? If the answer is other researchers studying this narrow problem without naming an external beneficiary, flag F4.

**Defense**: Name a concrete external beneficiary (a user, a deployed system, a policy question) in the first paragraph of the Introduction.

### F5: Capability Mismatch
The student cannot execute the idea within its lifecycle. The idea is valid, but the student lacks the skills, time, or resources.

**Detection**: Run the lifecycle-capability matching from Step 3 of the idea evaluator. Two or more mismatch flags fire.

**Defense**: Narrow scope, partner with someone who has the missing skill, reframe the category, or pivot.

### F6: Unverifiable Claim
The idea depends on an empirical claim that cannot be verified from the planned experiments.

**Detection**: What experiment, if it produced a specific result, would prove the main claim? If the student cannot design such an experiment, or the experiment is out of scope, flag F6.

**Defense**: Design the decisive experiment explicitly and put it at the top of the experiments plan. If infeasible, pivot the claim.

### F7: Ethical or Data-Access Blocker
The idea needs data or human subjects the student cannot access. IRB approval missing; proprietary data; privacy constraint.

**Detection**: Is all required data currently accessible? Is IRB approval in place if human subjects are involved? If any required resource is missing and cannot be secured within the idea\'s lifecycle, flag F7.

**Defense**: Secure access before proceeding. For IRB, file early. For proprietary data, secure a partnership.

### F8: Overly Ambitious Scope
The idea promises too much in the contribution list. Example: we propose a benchmark, a new method, theoretical analysis, and a deployed system in a single paper.

**Detection**: Count the contribution bullets in the proposed Introduction. More than four, or the bullets span distinct paper types (benchmark + method + theory + system), flag F8.

**Defense**: Cut the contribution list to two or three items. Split remaining items into a follow-up paper.

### F9: Solution Hunting for a Problem
The idea begins with a technique the student wants to use and searches for a problem it fits. Often produces papers where the problem feels contrived and the experiments are not decisive.

**Detection**: Did the student encounter the problem in practice, or did they start from a technique they wanted to apply? If the student cannot name a concrete real-world failure that motivated the work, flag F9.

**Defense**: Restart from the problem side. Interview users, run a pilot study, or document a real failure that motivates the technique.

### F10: No Failure Case Considered
The idea treats the method as a silver bullet. No discussion of where it fails, under what conditions, or what the limitations are. Reviewers flag this as overclaiming.

**Detection**: Under what conditions does the method fail, and what is the plan for the Limitations section? If the student cannot name two failure modes, flag F10.

**Defense**: Preregister two failure modes and a Limitations section before starting experiments. Include failure cases in the case-study section.

---

## Severity Escalation Logic

| Severity | Condition |
|----------|-----------|
| **CRITICAL** | The flaw cannot be defended within the idea\'s lifecycle given current resources, or two or more MAJOR flaws are present |
| **MAJOR** | The flaw requires 2–4 weeks of dedicated work to defend |
| **MINOR** | The flaw can be addressed in under a week of writing or literature work |

**Verdict implications**:
- Any CRITICAL flaw → verdict is **Reject and Pivot**. Do not proceed with this version.
- Two or more MAJOR flaws → verdict is **Accept with Revisions**. Defend all flaws before starting experiments.
- At most one MAJOR flaw and any MINOR flaws → compatible with **Strong Accept**, subject to other evaluation steps.
