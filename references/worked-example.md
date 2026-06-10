# Worked Example: Complete Review of a Sample Paper

This example demonstrates the expected AI agent output at each phase, using a realistic but flawed PhD thesis chapter.

---

## Example Input

**Title:** "The Effect of Social Media Use on Academic Performance Among University Students: A Survey Study"

**Level:** PhD Dissertation (claimed)

**Abstract (provided):**
> This study investigates the relationship between social media use and academic performance. Social media has become increasingly prevalent in modern society. Many students use social media platforms. A questionnaire was distributed to 150 students at a local university. The results showed that social media use was significantly negatively correlated with GPA (r = -0.34, p < 0.05). This study proves that social media harms academic performance and has important implications for educators and policymakers. Future research should investigate other variables.

---

## Phase 1 Output — Initial Triage

**Submission Profile Card:**
```
═══════════════════════════════════════════════════
SUBMISSION PROFILE CARD
═══════════════════════════════════════════════════
Type:           PhD Dissertation (single chapter/article submitted)
Level:          PhD
Field:          Educational Psychology / Higher Education
Methodology:    Quantitative (survey-based correlational)
Completeness:   Abstract provided only — full paper assumed
Abstract score: 4/10
  ✅ Background/context: Present (weak)
  ✅ Aim: Present (vague)
  ✅ Method: Present (minimal)
  ✅ Results: Present (one correlation reported)
  ❌ Conclusion/implication: Present but fatally flawed (overclaims causation)
Scope:          Over-scoped relative to method
Language:       Non-native English signals present
─────────────────────────────────────────────────
STRUCTURAL ISSUES:
  🔴 CRITICAL: Abstract overclaims causation ("proves that social media harms")
  🟠 MAJOR:    Abstract conclusion has no theoretical grounding
  🟡 MINOR:    Background section of abstract contains no-content filler sentences
═══════════════════════════════════════════════════
```

**Phase Summary:**
```
✅ Phase 1 Complete: Initial Triage
Score: N/A (structural phase)
Critical Issues: 1
Major Issues: 1
Minor Issues: 2
Key Finding: Abstract contains a causal claim from correlational data — this is the paper's central flaw.
```

---

## Phase 2 Output — Research Problem

**Findings:**

🔴 **CRITICAL-001: Research Question Not Identified**
- Location: Abstract / Introduction (not provided)
- Issue: No explicit RQ stated. "Investigates the relationship" is an aim, not a research question.
- Fix: State RQ as: "To what extent is social media use associated with academic performance (GPA) among undergraduate students at [institution]?"

🔴 **CRITICAL-002: Overclaimed Significance**
- Location: Abstract, sentence 7
- Issue: "This study proves that social media harms academic performance" — no correlational study can prove causation, and r = -0.34 accounts for only 11.6% of variance (R² = 0.116), leaving 88.4% unexplained.
- Fix: Replace with: "Findings suggest a modest negative association between social media use and GPA, consistent with [prior studies]."

🟠 **MAJOR-001: Gap Not Established**
- Issue: "Social media has become increasingly prevalent" is context, not a knowledge gap. What specifically is unknown? What contradictory evidence exists? The abstract provides none.
- Fix: State what prior studies show and where they disagree or what they haven't examined.

🟠 **MAJOR-002: Novelty Not Justified**
- Issue: Social media and academic performance is one of the most studied topics in educational psychology (hundreds of studies). Claiming a PhD contribution requires demonstrating what this study adds that prior work hasn't covered.
- Fix: Conduct systematic search; justify specific gap (context? mediating variables? longitudinal?).

**Score: 3.5/10**

---

## Phase 3 Output — Literature Review

*(Assuming minimal LR based on abstract)*

🔴 **CRITICAL-003: No Theoretical Framework**
- Issue: No theory is identified to explain WHY social media would affect academic performance. Without theory, there is no mechanism, no hypothesis derivation, and no contribution.
- Fix: Consider: Cognitive Load Theory, Time Displacement Hypothesis, Self-Regulation Theory, or Social Capital Theory. Choose one and justify.

🟠 **MAJOR-003: No Evidence of Coverage**
- Issue: Abstract cites no prior work. A PhD-level LR must demonstrate comprehensive coverage of a highly active research area.
- Fix: Literature review must cover at minimum: Junco (2012), Paul et al. (2012), Karpinski et al. (2013), Lau (2017), and systematic reviews by Abi-Jaoude et al. (2020) and Valkenburg et al. (2022).

**Score: 2.0/10** (estimated — full review pending full text)

---

## Phase 4 Output — Methodology

🔴 **CRITICAL-004: Causal Design Mismatch**
- Location: Implicit in entire paper
- Issue: Study uses cross-sectional correlation but claims causal effect ("harms"). Cross-sectional designs cannot establish temporal precedence or rule out confounds.
- Why it matters: This invalidates the central contribution claim and the policy implications.
- Fix: (a) Reframe all causal language as correlational throughout, OR (b) redesign as longitudinal or experimental if contribution requires causality.

🔴 **CRITICAL-005: Sample Size Inadequacy for PhD**
- Location: Abstract — "150 students at a local university"
- Issue: For a PhD dissertation claiming generalizability, N=150 convenience sample from one institution is insufficient. Power analysis not reported.
- Why it matters: Effect size r = -0.34 with N=150 gives power = ~0.97 for this correlation, so the sample is technically sufficient for this specific test — BUT generalizability is severely limited by single-institution convenience sampling.
- Fix: Report power analysis; acknowledge single-institution limitation prominently; remove any generalizability claims.

🔴 **CRITICAL-006: No Reliability Reported**
- Issue: Questionnaire described but no reliability coefficient reported. We don't know if the social media use measure is reliable.
- Fix: Report Cronbach's α (or McDonald's ω) for all multi-item scales.

🟠 **MAJOR-004: Convenience Sample Without Acknowledgment**
- Issue: "Students at a local university" = convenience sample. This limits generalizability but is not acknowledged.
- Fix: Acknowledge sampling limitation explicitly; remove global generalizability claims.

🟠 **MAJOR-005: No IRB Approval Mentioned**
- Issue: No ethics approval mentioned for human subjects research.
- Fix: Add IRB approval statement with institution and approval reference.

**Score: 3.0/10**

---

## Phase 5 Output — Data & Analysis

🟠 **MAJOR-006: Incomplete Statistical Reporting**
- Location: Abstract, results sentence
- Issue: Reports r = -0.34, p < 0.05 — but missing: 95% CI for r, effect size interpretation, N in parentheses, exact p-value.
- APA 7 format should be: r(148) = -.34, p = .XXX, 95% CI [-.XX, -.XX]
- Fix: Report complete statistics per APA 7th Edition.

🟠 **MAJOR-007: No Effect Size Interpretation**
- Issue: r = -0.34 is a medium effect (Cohen, 1988) but only explains 11.6% of variance. This is reported as if definitive; the remaining 88.4% of variance is unaccounted for.
- Fix: Add: "This represents a medium effect (Cohen, 1988), suggesting that social media use accounts for approximately 12% of variance in GPA. The majority of variance in academic performance is attributable to other factors."

🟠 **MAJOR-008: No Confound Control**
- Issue: Correlation between social media and GPA may be explained by confounds: time management skills, self-regulation, prior academic ability, study habits, motivation. None addressed.
- Fix: Either control for key confounds in regression, or acknowledge as major limitation.

**Score: 4.5/10**

---

## Phase 6 Output — Argumentation & Writing

🔴 **CRITICAL-007: Causal Language in Conclusion**
- Location: Abstract, conclusion sentence
- Issue: "proves that social media harms academic performance" — correlation cannot prove causation; r = -.34 is not "harm" — it is association.
- Fix: "Findings suggest a statistically significant negative association between social media use and GPA, consistent with prior research (cite). Longitudinal research is needed to establish directionality."

🟡 **MINOR-001: Abstract Filler Sentences**
- Location: Abstract, sentences 2–3
- Issue: "Social media has become increasingly prevalent in modern society. Many students use social media platforms." — These sentences add no information.
- Fix: Replace with one sentence citing a statistic and its source.

🟡 **MINOR-002: Future Research Directions Vague**
- Location: Abstract, final sentence
- Issue: "Future research should investigate other variables" — this is uninformative. Which variables? Based on what theoretical rationale?
- Fix: Specify: "Future research should examine mediating variables (e.g., self-regulation, study habits) and use longitudinal designs to clarify the direction of the association."

**Score: 4.0/10**

---

## Phase 7 Output — Contribution & Ethics

🔴 **CRITICAL-008: Insufficient PhD Contribution**
- Issue: A correlational cross-sectional survey on social media and GPA using N=150 convenience sample from one institution with no theoretical framework is NOT a doctoral-level contribution. This design has been used hundreds of times. There is no original contribution demonstrated.
- Fix: To salvage, must: (1) identify what specific gap this fills that prior studies haven't; (2) add a theoretical framework; (3) potentially add variables that have not been studied; (4) use a more rigorous design.

🔴 **CRITICAL-009: No Ethics Mention**
- Issue: Human subjects study with no IRB mention.
- Fix: Add ethics approval statement.

**Score: 2.5/10**

---

## Phase 8 — Synthesis & Final Verdict

### Score Matrix

| Dimension | Score | Weight (PhD) | Weighted |
|-----------|-------|-------------|---------|
| Research Problem | 3.5 | 15% | 0.53 |
| Literature Review | 2.0 | 12% | 0.24 |
| Theoretical Framework | 1.0 | 10% | 0.10 |
| Methodology | 3.0 | 20% | 0.60 |
| Data Analysis | 4.5 | 15% | 0.68 |
| Results | 4.5 | 8% | 0.36 |
| Discussion | 3.0 | 10% | 0.30 |
| Conclusions | 2.0 | 5% | 0.10 |
| Writing Quality | 4.5 | 3% | 0.14 |
| Ethics | 2.0 | 2% | 0.04 |
| **TOTAL** | | **100%** | **3.09** |

**Score Cap Applied:** CRITICAL ethics violation (no IRB) → capped at 3.9
**Final Score: 3.09 → REJECT** 💀

### Verdict

```
╔══════════════════════════════════════════════════╗
║  Score:    3.09 / 10.0                          ║
║  Decision: REJECT 💀                            ║
╠══════════════════════════════════════════════════╣
║  Strongest dimension: Data Analysis (4.5/10)    ║
║  Weakest dimension: Theoretical Framework (1.0) ║
║  Critical issues: 9                             ║
║  Major issues: 8                               ║
╚══════════════════════════════════════════════════╝
```

**9 CRITICAL issues · 8 MAJOR issues · 3 MINOR issues**

This submission does not meet the minimum standards for a PhD dissertation. The primary failures are: (1) a cross-sectional design used to make causal claims, (2) no theoretical framework, (3) no original contribution to the field (hundreds of identical studies exist), and (4) no ethics approval documentation.

The topic area is valid and well-motivated. However, to become a viable PhD contribution, the study would require: a systematic review of prior work identifying a genuine gap, a theoretical framework, a more rigorous design (longitudinal or experimental), multivariate analysis controlling for confounds, and complete ethical documentation.

---

## Key Teaching Points from This Example

1. **Most common PhD-level failure**: Correlational design + causal language = automatic CRITICAL
2. **Second most common**: No theoretical framework for a PhD is a fatal gap
3. **Third most common**: Contribution claim not justified — "another survey" is not a PhD
4. **Statistics**: r = -0.34, p < .05 is real but modest — proper interpretation matters
5. **Ethics**: Always ask. Always.
