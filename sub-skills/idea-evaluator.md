# Sub-Skill: Idea Evaluator

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

## Purpose
Evaluate a research idea before significant time is invested. This phase assesses idea quality, novelty, feasibility, and paradigm-shift potential using a structured five-dimension framework, fatal-flaws audit, lifecycle-capability matching, and feasibility check. It is designed to catch weak ideas early and shape promising ones before writing begins.

**Trigger**: User submits a research idea, proposal, or asks for feasibility/novelty assessment. Also used when comparing candidate ideas or checking for scope creep.

**Not for**: Reviewing completed manuscripts (use pre-submission-reviewer or the full 8-phase review), brainstorming new ideas from scratch, or evaluating benchmark contributions specifically (use the benchmark paper assessment in paper-structure-auditor).

---

## Step 1: First Impression and Paper-Type Positioning

Read the user\'s idea description. Determine the paper type positioning:

| Type | Definition | Narrative Axis |
|------|-----------|----------------|
| **Novel Problem** | Main contribution is a new problem formulation | Goal / Problem Formulation carries weight |
| **Novel Method** | Main contribution is a new technique solving an existing problem | Key Idea / Mechanism carries weight |
| **New Setting** | Existing method applied to a new domain or context | Adaptation justification carries weight |

Can you write a one-sentence story? If you cannot, the idea is not yet clear enough for evaluation — ask the user to restate.

---

## Step 2: Fatal-Flaws Audit (Early Gate)

**Run before scoring.** Check for the ten canonical fatal flaws (see references/fatal-flaws-reference.md for full details). Each flaw has a detection rule and a defense strategy.

| # | Fatal Flaw | Detection Rule | Defense Strategy |
|---|-----------|---------------|-----------------|
| F1 | No novelty vs. closest prior work | Cannot name a specific contribution over the strongest baseline in one sentence | Position against closest prior work; name the axis of dominance |
| F2 | Wrong venue fit | Contribution type does not appear in the target venue\'s recent top papers | Switch venue or reshape contribution |
| F3 | Baseline is not the real baseline | Chosen baseline is >12 months old or not the current SOTA | Add latest SOTA as primary baseline; document recency cutoff |
| F4 | No compelling motivation | Cannot name an external beneficiary beyond other researchers | Name a concrete external beneficiary in the first paragraph |
| F5 | Capability mismatch | Two or more lifecycle-capability flags fire | Narrow scope, partner, reframe category, or pivot |
| F6 | Unverifiable claim | No experiment can prove the main claim | Design the decisive experiment explicitly; if infeasible, pivot the claim |
| F7 | Ethical/data-access blocker | Required data is inaccessible or IRB is missing | Secure access before proceeding; file IRB early |
| F8 | Overly ambitious scope | More than 4 contribution bullets, or bullets span distinct paper types | Cut to 2–3 items; split remainder into follow-up |
| F9 | Solution hunting for a problem | Started from a technique, not a concrete failure case | Restart from the problem side; interview users or document a real failure |
| F10 | No failure case considered | Cannot name two conditions where the method fails | Preregister failure modes and a Limitations section |

**Short-circuit rule**: If any fatal flaw is tagged **CRITICAL** (cannot be defended within the idea\'s lifecycle given current resources), stop here. Emit verdict: **Reject and Pivot**. Output only Steps 1, 2, and 8.

If no CRITICAL flaw is found, continue to Step 3.

---

## Step 3: Lifecycle and Capability Matching

Map the idea onto one of six lifecycle categories and match against the user\'s capability:

| Category | Typical Duration | Key Requirements |
|----------|-----------------|-----------------|
| Application | 3–6 months | Domain expertise, engineering |
| Foundational Theory | 6–18 months | Mathematical maturity, proof skills |
| Cross-Disciplinary | 4–9 months | Collaboration across fields |
| Frontier Exploration | 6–12 months | Compute, data, novelty tolerance |
| Data-Intensive | 4–8 months | Data access, annotation budget |
| Innovative Technique | 4–12 months | Strong engineering, experimental design |

Assess fit:
- **Green**: capability matches lifecycle; realistic execution window
- **Yellow**: some gaps but recoverable with partners or scope adjustment
- **Red**: fundamental mismatch; idea will fail or be overtaken

---

## Step 4: Five-Dimension Scoring

Score the idea on each dimension using the rubric below (see references/five-dimensions-reference.md for full details). Each score must cite specific evidence from the user\'s description.

| Dimension | Definition | 9–10 | 6–8 | 3–5 | 1–2 |
|-----------|-----------|---------|-------|-------|-------|
| **Higher** | Effectiveness/accuracy gains | Principled new signal or feedback loop; multi-point gains | Known signals in new setting; modest gains | Standard variant; gains within noise | No effectiveness advance |
| **Faster** | Efficiency/cost reduction | Closes well-quantified efficiency gap; >3x speedup | Targets known bottleneck; 1.5–3x improvement | Mentions efficiency but no mechanism | Does not address efficiency |
| **Stronger** | Robustness/generalization | Addresses known brittleness with principled mechanism; cross-domain eval | Concrete mechanism but single-domain eval | Lip service without mechanism | Does not address robustness |
| **Cheaper** | Data/solution cost reduction | Fraction of naive annotation cost; order-of-magnitude deployment reduction | 2–5x reduction through known mechanism | Mentioned but not quantified | Does not consider cost |
| **Broader** | Cross-domain/unification | Non-obvious transplantation with mechanism; unifies 3+ task families | Transplants known idea; unifies 2 families | Suggests connection without mechanism | Siloed; no cross-domain aspect |

**Aggregate rules**:
- Top dimension at 8+ and a second at 6+: strong thesis. Emphasise these in the paper.
- Three or more dimensions at 5 or below: thin idea. Find the dominant axis or pivot.
- All five at 4 or below: Reject and Pivot.
- No dimension reaches 7: idea is vague; ask user to name the dominant axis.

---

## Step 5: Paradigm-Shift Probe

Test the idea against four questions:

| Probe | Question | Signal of Yes |
|-------|----------|---------------|
| First Principles | Does it challenge an assumption the field takes for granted? | Starts with everybody assumes X, but what if X is wrong |
| Elephant in the Room | Does it address a problem the community sees but avoids? | Known-for-years problem with no prior work |
| Technology Cycle | Does a recent shift make this idea newly feasible? | Depends on capability that did not exist 2 years ago |
| Hamming\'s Rule | If this succeeded, would it change the community\'s top priorities? | Colleagues light up; landmark potential |

**Scoring**: Yes = 2, Partial = 1, No = 0. Total 0–8.
- 0–2: Pure incremental. Frame as incremental.
- 3–4: Incremental with disruptive seeds. Call out the disruptive aspect.
- 5–6: Disruptive potential. Consider deeper framing.
- 7–8: Genuine paradigm-shift candidate.

---

## Step 6: Feasibility Check

Assess against stated resources:

| Risk | Assessment |
|------|-----------|
| Compute risk | Does the experiment fit on stated hardware? |
| Data risk | Is required data accessible, or does it need expensive annotation? |
| Engineering risk | Does implementation match the user\'s skill stack? |
| Timeline risk | Does estimated duration fit within the idea\'s lifecycle? |

Flag each as **Low**, **Medium**, or **High**. High risks require explicit mitigation suggestions.

---

## Step 7: Integrity Gate

Before emitting the verdict, verify:

1. Every dimension score cites specific evidence from the user\'s description (no gut feeling scores).
2. Feasibility claims reference the user\'s stated resources, not generic assumptions.
3. Novelty claims cite specific prior work or are labelled *unverified; literature check required*.
4. Fatal flaws are specific and actionable (this might not work is not a flaw statement).
5. Verdict is consistent with scoring: Strong Accept requires at least two dimensions at 8+ and zero CRITICAL flaws.
6. Paradigm-shift claim cites which probing question was answered positively.

---

## Step 8: Final Verdict

| Verdict | Criteria |
|---------|----------|
| **Strong Accept** | 2+ dimensions at 8+, no fatal flaws, capability match green, lifecycle fit |
| **Accept with Revisions** | Some dimensions weak, fixable flaws, or lifecycle mismatch that can be shortened |
| **Reject and Pivot** | Dominated by prior work, unfixable capability mismatch, or more than one fatal flaw |

---

## Output Format

`
IDEA EVALUATION REPORT

1. FIRST IMPRESSION
   - Paper type: [Novel Problem / Novel Method / New Setting]
   - One-sentence story: ...

2. FATAL-FLAWS AUDIT
   | # | Flaw | Severity | Defense |
   |---|------|----------|---------|
   | ... | ... | CRITICAL/MAJOR/MINOR | ... |

   [If any CRITICAL: stop here with verdict Reject and Pivot]

3. LIFECYCLE AND CAPABILITY MATCH
   | Aspect | User Input | Assessment |
   |--------|-----------|-----------|
   | Idea category | ... | ... |
   | Lifecycle | ... months | ... |
   | Weekly hours | ... | ... |
   | Fit | ... | Green/Yellow/Red |

4. FIVE-DIMENSION RADAR
   | Dimension | Score | Evidence | Lift Suggestion |
   |-----------|-------|----------|-----------------|
   | Higher | ... | ... | ... |
   | Faster | ... | ... | ... |
   | Stronger | ... | ... | ... |
   | Cheaper | ... | ... | ... |
   | Broader | ... | ... | ... |

5. PARADIGM-SHIFT PROBE
   | Probe | Yes/No | Rationale |
   |-------|---------|-----------|
   | First Principles | ... | ... |
   | Elephant in the Room | ... | ... |
   | Technology Cycle | ... | ... |
   | Hamming\'s Rule | ... | ... |
   Disruptive potential: [none / possible / strong]

6. FEASIBILITY
   | Risk | Level | Mitigation |
   |------|-------|-----------|
   | Compute | ... | ... |
   | Data | ... | ... |
   | Engineering | ... | ... |
   | Timeline | ... | ... |

7. INTEGRITY GATE RESULT
   - Gate 1–6: [pass/fail]

8. VERDICT: [Strong Accept / Accept with Revisions / Reject and Pivot]
   Top three actions:
   1. ...
   2. ...
   3. ...
`
