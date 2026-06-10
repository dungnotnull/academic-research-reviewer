# Sub-Skill: Data & Analysis Auditor

## Purpose
Audit the rigor, appropriateness, and accuracy of data analysis — whether statistical, qualitative, or mixed. This phase checks that conclusions are actually supported by the analyses performed.

---

## Dimension 5: Data Quality & Analysis (15% both levels)

---

## Step 1: Data Quality Assessment

### 1.1 Data Reporting Completeness

**Quantitative studies must report:**
- [ ] Sample size (final N after attrition/exclusion)
- [ ] Missing data: amount, pattern (MCAR/MAR/MNAR), and handling method
- [ ] Outliers: detection method and treatment decision
- [ ] Descriptive statistics for all key variables (M, SD, range, skewness, kurtosis)
- [ ] Normality test results (Shapiro-Wilk for N<50, Kolmogorov-Smirnov for N>50, or visual inspection with QQ plots)
- [ ] Data screening results

**Data reporting issues:**

| Issue | Severity |
|-------|----------|
| Missing data not reported | 🟠 MAJOR |
| Listwise deletion without MCAR justification | 🟡 MINOR |
| No outlier analysis | 🟡 MINOR |
| No descriptive statistics | 🟠 MAJOR |
| Normality assumed without testing | 🟡 MINOR |

### 1.2 Missing Data Handling

| Method | When Appropriate |
|--------|----------------|
| Listwise deletion | Only if MCAR and <5% missing |
| Mean imputation | Simple but biased — note limitations |
| Multiple imputation (MI) | Preferred for MAR data |
| Full information maximum likelihood (FIML) | SEM/CFA contexts |
| EM algorithm | MAR data |

Missing data > 20% without MI or discussion → 🟠 MAJOR
Missing data > 40% → 🔴 CRITICAL (validity threat)

---

## Step 2: Statistical Analysis Audit (Quantitative)

### 2.1 Statistical Test Selection

Every statistical test choice must be evaluated for appropriateness:

**Assumption violations — check each test:**

| Test | Key Assumptions to Verify |
|------|--------------------------|
| Independent t-test | Normal distribution, homogeneity of variance, independence |
| ANOVA | Normality, homogeneity of variance, independence, no sphericity violation |
| Pearson correlation | Linearity, bivariate normality, no extreme outliers |
| Linear regression | Linearity, independence of errors, homoscedasticity, normality of residuals, no multicollinearity |
| Logistic regression | No multicollinearity, adequate cell sizes, linearity of logit |
| Chi-square | Expected cell frequencies ≥ 5, independence |
| Repeated measures ANOVA | Sphericity (Mauchly's test), normality |
| SEM / CFA | Multivariate normality, adequate N (n≥200 recommended), model identification |
| Hierarchical regression | All regression assumptions + order justification |
| Factor analysis | KMO ≥ 0.60, Bartlett's test significant, N ≥ 5× items |

**Statistical choice mismatch flags:**

| Mismatch | Severity |
|----------|----------|
| Parametric test on ordinal data without justification | 🟠 MAJOR |
| Pearson on non-linear relationship | 🟠 MAJOR |
| Multiple t-tests instead of ANOVA (inflated Type I error) | 🟠 MAJOR |
| Regression with N < 10× predictors | 🟡 MINOR |
| No multicollinearity check in regression | 🟡 MINOR |
| SEM with N < 100 without justification | 🟠 MAJOR |
| Assumptions tested but violations ignored | 🔴 CRITICAL |
| No assumptions tested at all | 🟠 MAJOR |

### 2.2 Results Reporting Standards

**Every statistical result must include:**
- Test statistic (t, F, χ², r, β, etc.)
- Degrees of freedom (where applicable)
- p-value (exact, not ">0.05" or "<0.001")
- Effect size (Cohen's d, η², r, f², ω², Cramér's V — as appropriate)
- Confidence intervals (95% CI) — increasingly required by top journals

**Effect size requirements:**
- Reporting p-value alone is insufficient → 🟡 MINOR
- No effect size at all → 🟠 MAJOR
- Effect size not interpreted (just reported) → 🟡 MINOR
- Misinterpretation of effect size magnitude → 🟡 MINOR

**Common effect size benchmarks (Cohen, 1988):**

| Test | Small | Medium | Large |
|------|-------|--------|-------|
| Cohen's d (t-test) | 0.20 | 0.50 | 0.80 |
| η² (ANOVA) | 0.01 | 0.06 | 0.14 |
| r (correlation) | 0.10 | 0.30 | 0.50 |
| f² (regression) | 0.02 | 0.15 | 0.35 |

### 2.3 p-value Interpretation Audit

Common p-value misinterpretations — each is a flag:

| Misinterpretation | Correct Interpretation | Severity |
|-------------------|----------------------|----------|
| "p < 0.05 proves the hypothesis" | p-value only measures probability of data given H₀ | 🟠 MAJOR |
| "p = 0.06 is marginally significant" | Not significant; "marginal" is not standard | 🟡 MINOR |
| "Large sample, small p = important finding" | p-value conflates with effect size | 🟡 MINOR |
| "Non-significant means no effect" | Absence of evidence ≠ evidence of absence | 🟠 MAJOR |
| "We accept H₀" | We fail to reject H₀ | 🟡 MINOR |
| Multiple comparisons without correction | Inflated Type I error | 🟠 MAJOR |

**Multiple comparison correction:**
- 3+ simultaneous tests require Bonferroni, Holm, FDR (Benjamini-Hochberg), or equivalent
- Absence of correction with multiple tests → 🟠 MAJOR

### 2.4 Advanced Statistical Issues

**Structural Equation Modeling (SEM) / CFA:**
- [ ] Model fit indices reported: CFI ≥ 0.95, TLI ≥ 0.95, RMSEA ≤ 0.06, SRMR ≤ 0.08
- [ ] Model modifications justified by theory, not just fit improvement
- [ ] Discriminant and convergent validity established
- [ ] AVE ≥ 0.50, CR ≥ 0.70 for each construct
- [ ] Common method bias addressed (Harman's single factor or CFA marker variable)

**Mediation analysis:**
- [ ] Bootstrap confidence intervals used (not Sobel test alone)
- [ ] 5000+ bootstrap samples
- [ ] Direct, indirect, and total effects reported
- [ ] Full vs. partial mediation distinguished

**Moderation analysis:**
- [ ] Mean-centering applied to continuous moderators
- [ ] Interaction term interpretation includes simple slopes
- [ ] Johnson-Neyman floodlight analysis for continuous moderators (best practice)

---

## Step 3: Qualitative Analysis Audit

### 3.1 Analysis Method Appropriateness

| Method | Requirements |
|--------|-------------|
| **Thematic Analysis** (Braun & Clarke) | 6-phase process documented; semantic vs. latent themes distinguished; theme names analytical not descriptive |
| **Content Analysis** | Coding scheme described; intercoder reliability reported (κ ≥ 0.70) |
| **Grounded Theory** | Open/axial/selective coding; theoretical sampling; saturation |
| **IPA (Interpretative Phenomenological Analysis)** | Experiential themes; idiographic before nomothetic |
| **Discourse Analysis** | Theoretical grounding; analytical framework specified |
| **Narrative Analysis** | Restorying documented; narrative structure analysis |

### 3.2 Coding Process Documentation

- [ ] Coding approach described (inductive, deductive, or combination)
- [ ] Codebook or code list provided (appendix acceptable)
- [ ] How codes were developed, refined, and collapsed described
- [ ] Negative case analysis conducted
- [ ] Member checking or peer debriefing described
- [ ] NVivo/Atlas.ti/MAXQDA use described (if used)

**Qualitative analysis issues:**

| Issue | Severity |
|-------|----------|
| Themes are just topic labels, not analytical insights | 🟠 MAJOR |
| No negative case analysis | 🟡 MINOR |
| Intercoder reliability not reported for content analysis | 🟠 MAJOR |
| κ < 0.70 without explanation | 🟠 MAJOR |
| Data overwhelms analysis (only quotes, no interpretation) | 🟠 MAJOR |
| Analysis entirely deductive for exploratory study | 🟡 MINOR |
| No analytic memos or audit trail | 🟡 MINOR |

### 3.3 Quote Use Quality

In qualitative papers, quotes must be:
- Purposeful — each quote adds something the paraphrase cannot
- Interpreted — never let a quote "speak for itself"
- Representative — mix of participants, not all from one person
- Balanced — include disconfirming perspectives

**Quote issues:**
- Quotes presented without interpretation → 🟡 MINOR
- All quotes from 2–3 participants only → 🟠 MAJOR
- Quotes selected to confirm only → 🔴 CRITICAL (bias)
- Extremely long quotes without purpose → 🟡 MINOR

---

## Step 4: Figure, Table, and Visualization Audit

### 4.1 Tables
- [ ] Every table has a title, number, and note where needed
- [ ] Column headers are clear
- [ ] Statistical tables include all required elements (M, SD, N, test stats, p, effect size)
- [ ] Tables are interpretable without reading the text
- [ ] No redundancy between table and text (don't repeat all numbers in prose)

### 4.2 Figures
- [ ] Every figure has a caption
- [ ] Axes are labeled with units
- [ ] Error bars defined (SD? SE? 95% CI?) — CRITICAL if present but undefined
- [ ] Color coding is accessible (not only red/green)
- [ ] Figure resolution adequate for publication

### 4.3 Data-Text Consistency
- [ ] Numbers in text match numbers in tables/figures
- [ ] Statistical claims in text accurately reflect table results
- [ ] No cherry-picked reporting (only significant results highlighted while non-significant buried)

Inconsistency between text and table → 🔴 CRITICAL

---

## Phase 5 Scoring Rubric

| Sub-dimension | Max Score | Your Score |
|--------------|-----------|------------|
| Data quality and screening | 1.5 | |
| Appropriateness of analytical method | 2.5 | |
| Assumption testing and violations | 2.0 | |
| Results reporting completeness | 2.0 | |
| Figure/table quality | 1.0 | |
| Data-text consistency | 1.0 | |
| **TOTAL** | **10** | |

---

## Phase 5 Output
List all analysis issues with specific location, test name, what was wrong, and what the correct approach should be. Present Phase Summary before proceeding to Phase 6.
