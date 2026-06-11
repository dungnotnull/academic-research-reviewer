# Reference: Writing Quality Standards

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

Used by: sub-skill pre-submission-reviewer.md (Dimension 3: English Grammar Review)

---

## Part 1: Grammar Rules for Non-Native English Authors

### G1: Article Usage
Singular countable nouns require an article (a, an, the) unless they are generic plurals or proper nouns.

| Bad | Good |
|-----|------|
| We propose novel method. | We propose a novel method. |
| in descending order | in a descending order |

### G2: Subject-Verb Agreement
Third-person singular subjects take third-person singular verbs.
- It predicts, it proposes, it improves.
- We propose, we show, we introduce.

### G3: Tense Consistency
Different sections have different default tenses:
- Abstract: present for claims, past for experiments
- Introduction: present for claims, past for related work
- Methodology: present tense
- Experiments: past tense
- Related Work: past tense
- Conclusion: present perfect

### G4: Sentence Complexity
One sentence, one main idea. Two verbs require a connector. Avoid comma splices.
- Bad: We propose a method has high efficiency.
- Good: We propose a method that has high efficiency.

### G5: Which vs. That
Use that for restrictive clauses; which for non-restrictive clauses set off by commas.

### G6: Passive Voice
Prefer active voice where the actor matters. Over-use of passive voice makes prose feel evasive.

### G7: Chinglish Patterns
Common patterns: direct translation of idioms, overuse of very, over-hedged statements, machine-translated drafts.

### G8: Punctuation in Quotations
Use logical punctuation: punctuation inside quotation marks only if part of the quoted material.

---

## Part 2: Banned AI-Tone Vocabulary

Three or more uses of any single term is a MAJOR finding.

Innovation hyperbole: innovative, pioneering, revolutionary paradigm, transformative framework
Performance hyperbole: superior, surpass, excel, remarkable, unprecedented, breakthrough performance
Contribution markers: general-purpose, is capable of
Logical connectives: notably, yet, yielding, at its essence
Overused verbs: encompass, differentiate, reveal, underscore, exceed, pave the way for, highlight the potential of
Overused phrases: profound challenges, stems from
Overused adjectives: rigid, impede

Replacement: propose, introduce, design, present, show, demonstrate, report, observe.

---

## Part 3: Overclaim Patterns

| Overclaim | Correction |
|-----------|------------|
| Our method is state-of-the-art | State SOTA on which benchmark, under which conditions |
| Comprehensive experiments | Name what the experiments showed |
| Extensive analysis | Name what the analysis found |
| We solve the problem of X | Usually improves on X rather than solves |
| We are the first to | Verify carefully |

Each overclaim is a MAJOR finding.

---

## Part 4: Em-Dash Rules

Em-dashes used as sentence connectors are banned. Use commas, colons, or periods instead.

Detection: every occurrence of the Unicode em-dash in body text is MAJOR unless in code or quotations.

---

## Part 5: Detection Heuristics

Banned-vocabulary: case-insensitive substring search; 3+ uses of same term = MAJOR; 1 use = MINOR.
Em-dash: search for Unicode em-dash; MAJOR in body, MINOR in quotations.
Overclaim: search for unconditional superlatives; each = MAJOR.
