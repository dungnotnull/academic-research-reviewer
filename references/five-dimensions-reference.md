# Reference: Five-Dimension Idea Scoring Framework

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

Used by: sub-skill idea-evaluator.md (Phase: Idea Evaluation)

---

## Origin and Purpose

This framework evaluates research ideas on five improvement dimensions derived from the insight: do not hunt for new problems with a solution in hand; instead, take a well-defined baseline and ask on which axis it can be improved. Each axis has canonical entry strategies and concrete examples.

When used for evaluation: given an idea, score how strongly it advances each axis versus the current baseline. Strong ideas usually dominate on one axis and hold their own on at least one more. Weak ideas are vague on four or more axes.

---

## Dimension 1: Higher (Effectiveness)

### Definition
Improves accuracy, quality, or effectiveness metrics over the strongest current baseline.

### Canonical Entry Strategies
- **Information or modality augmentation**: Does the baseline ignore an input signal that would help?
- **Feedback-driven refinement**: Can execution feedback (errors, failures) drive iterative self-correction?
- **Error-driven root-cause analysis**: Run the baseline, cluster failures, identify the dominant failure mode, and target it.

### Scoring Rubric
| Score | Criteria |
|-------|----------|
| 9–10 | Principled new input signal or feedback loop that no prior work exploits; multi-point accuracy gains |
| 6–8 | Combines known signals or applies known feedback in a new setting; modest but real gains |
| 3–5 | Standard prompt-engineering or fine-tuning variant; gains within noise of stronger baselines |
| 1–2 | Does not obviously advance effectiveness |

---

## Dimension 2: Faster (Efficiency)

### Definition
Reduces wall-clock time, token cost, memory footprint, or compute budget while preserving effectiveness.

### Canonical Entry Strategies
- **Caching and experience reuse**: Cache successful trajectories for reuse
- **Parallelisation and decoupling**: Break serial pipelines into independent parallel sub-tasks
- **Early exit and dynamic routing**: Route simple cases to cheap models, escalate only hard cases

### Scoring Rubric
| Score | Criteria |
|-------|----------|
| 9–10 | Identifies a large, well-quantified efficiency gap and closes it (>3x speedup with no accuracy loss) |
| 6–8 | Targets a known efficiency bottleneck with plausible mechanism (1.5–3x improvement) |
| 3–5 | Mentions efficiency but lacks a specific mechanism; gains likely marginal |
| 1–2 | Does not address efficiency |

---

## Dimension 3: Stronger (Robustness and Generalization)

### Definition
Maintains performance under noise, out-of-distribution inputs, or cross-domain transfer.

### Canonical Entry Strategies
- **Noise tolerance and fault tolerance**: Handle malformed or ambiguous inputs gracefully
- **Exception recovery**: Detect failures and retry with alternatives
- **Decoupled representations**: Separate general reasoning from domain-specific knowledge for zero-shot transfer

### Scoring Rubric
| Score | Criteria |
|-------|----------|
| 9–10 | Directly addresses known brittleness with principled mechanism; plans cross-domain evaluation |
| 6–8 | Concrete mechanism but evaluates on single domain |
| 3–5 | Lip service to robustness without mechanism |
| 1–2 | Does not address robustness |

---

## Dimension 4: Cheaper (Data or Solution Cost)

### Definition
Reduces data annotation cost, training cost, or deployment cost while preserving effectiveness.

### Canonical Entry Strategies
- **LLM-based data synthesis**: Use foundation models to generate labelled training data
- **Active learning with human in the loop**: Select smallest sample set for human review
- **Knowledge distillation**: Distill large model reasoning into small deployable model

### Scoring Rubric
| Score | Criteria |
|-------|----------|
| 9–10 | Produces high-quality dataset at fraction of naive cost; order-of-magnitude lower deployment cost |
| 6–8 | Reduces cost by 2–5x through known mechanism |
| 3–5 | Cost reduction mentioned but not quantified |
| 1–2 | Does not consider cost |

---

## Dimension 5: Broader (Cross-Domain and Unification)

### Definition
Transplants a mature idea from one domain to another, or unifies a fragmented set of tasks under a single framework.

### Canonical Entry Strategies
- **Cross-domain transplantation**: Apply a mature technique from one field to another
- **Generalisation and unification**: Unify a family of tasks under a single framework

### Scoring Rubric
| Score | Criteria |
|-------|----------|
| 9–10 | Non-obvious transplantation with mechanism; unifies 3+ task families |
| 6–8 | Transplants known idea; unifies 2 task families |
| 3–5 | Suggests connection without concrete mechanism |
| 1–2 | Siloed; no cross-domain aspect |

---

## Summary Table

| Dimension | Core Goal | Entry Strategies | Illustrative Example |
|-----------|----------|-----------------|---------------------|
| Higher | Accuracy and effectiveness | Augmentation; feedback-driven refinement; error-driven root-cause analysis | MCTS inference in Alpha-SQL |
| Faster | Efficiency and cost reduction | Caching; parallelisation; early exit and dynamic routing | Zero-inference data selection in LEAD |
| Stronger | Robustness and generalization | Noise/fault tolerance; exception recovery; decoupled representations | Intent-clarification agents |
| Cheaper | Data or solution cost | LLM-based synthesis; active learning; knowledge distillation | Reverse-synthesis in StatQA |
| Broader | Cross-domain and unification | Cross-domain transplantation; abstraction and unification | Workflow search in AFlow |

---

## Aggregate Rules

- **Top dimension at 8+ and a second at 6+**: this is the paper\'s thesis. Emphasise these two in the Introduction.
- **Three or more dimensions at 5 or below**: the idea is thin. Either find the dimension where the idea really shines and sharpen it, or pivot.
- **All five dimensions at 4 or below**: Reject and Pivot.
- **No single dimension reaches 7**: the idea is vague. Ask the user to name the single dominant axis before re-evaluating.

---

## Common Scoring Failures

- **Inflation**: scoring every dimension 7 or 8 to be generous destroys the signal. Use 5 as the default and justify upward.
- **Deflation**: scoring every dimension 3 or 4 signals that you did not understand the idea; re-read.
- **Uncited evidence**: a score without a specific sentence from the user\'s idea is not a real score.
- **Generic lift suggestions**: try a different prompt is not a lift. Name the entry strategy from this reference.
- **Score and verdict mismatch**: a Strong Accept verdict with no dimension above 7 is incoherent. Realign.
