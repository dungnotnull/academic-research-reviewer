# Reference: Field-Specific Review Standards

Different academic disciplines have distinct methodological traditions, reporting conventions, and contribution standards. This reference guides field-appropriate review adjustments.

---

## Social Sciences (Psychology, Sociology, Education, Political Science)

### Preferred Methodologies
- Quantitative: surveys, experiments, quasi-experiments, longitudinal designs
- Qualitative: phenomenology, grounded theory, case study, ethnography
- Mixed methods increasingly standard

### Reporting Standards
- APA 7th Edition (primary)
- JARS (Journal Article Reporting Standards) for quantitative and qualitative
- Effect sizes mandatory in most top journals
- Open Science Framework (OSF) pre-registration increasingly required

### Common Weaknesses to Flag
- Convenience sampling (WEIRD problem: Western, Educated, Industrialized, Rich, Democratic)
- Self-report bias without CMB assessment
- Cross-sectional designs for causal claims (extremely common)
- Underpowered studies
- Scale adaptation without re-validation

### Contribution Standards
- PhD: Must advance theory or provide substantial empirical contribution
- Replication studies: Valuable but must be justified as direct or conceptual replication

---

## Health Sciences & Medicine

### Preferred Methodologies
- RCTs as gold standard for interventions
- Systematic reviews and meta-analyses at top of evidence hierarchy
- Cohort and case-control for observational
- Mixed methods for health services research

### Reporting Standards
- CONSORT (RCTs), STROBE (observational), PRISMA (systematic reviews)
- GRADE for certainty of evidence
- Vancouver/AMA citation style
- ICMJE authorship criteria must be met

### Critical Checks
- CONSORT/STROBE/PRISMA adherence (absence = 🟠 MAJOR)
- Trial registration (ClinicalTrials.gov or equivalent) — absence = 🟠 MAJOR
- Blinding adequacy
- Intention-to-treat analysis for RCTs
- Number needed to treat (NNT) or absolute risk reduction
- Conflict of interest from industry funding (extra scrutiny)

### Field-Specific Flags
- Surrogate endpoints without clinical validation
- Composite outcomes without component reporting
- Per-protocol analysis without ITT
- Underpowered pilot presented as definitive

---

## Computer Science & Engineering

### Preferred Methodologies
- Experimental (benchmark comparison)
- Simulation / modeling
- System design and evaluation
- User studies (HCI)

### Reporting Standards
- IEEE or ACM citation formats
- Algorithm pseudocode or implementation details for reproducibility
- Benchmark datasets must be standard and cited
- Ablation studies expected for complex systems

### Critical Checks
- Reproducibility: code availability, dataset availability
- Baseline comparisons: are comparators state-of-the-art?
- Statistical testing for performance comparisons (not just showing numbers)
- Computational complexity analysis
- Generalizability beyond benchmark datasets

### Field-Specific Flags
- No statistical significance testing on performance metrics
- Comparisons to outdated baselines
- Results on biased or unrepresentative benchmarks
- Missing ablation studies for neural/ML architectures
- No error analysis / failure case analysis

---

## Business, Management & Economics

### Preferred Methodologies
- Quantitative: surveys, archival data, experiments, time-series
- Qualitative: case studies, interviews
- Mixed methods
- Econometrics (IV, DID, RDD, PSM) for causal identification

### Reporting Standards
- APA, Chicago, or journal-specific
- Financial/economic data: source, time period, currency, deflation method
- Endogeneity must be addressed in regression studies
- Industry context required (sector, geography, time period)

### Critical Checks
- Endogeneity: reverse causality, omitted variable bias — if not addressed, major issue
- Industry/country/time period generalizability
- Survivorship bias in firm-level data
- Common method variance in survey-based studies
- Construct validity of survey measures
- Response rate and non-response bias

### Field-Specific Flags
- Claiming causality from OLS regression without IV/DID/RDD/PSM
- Using Likert scales without reliability testing
- Ignoring industry or country fixed effects
- Financial data without inflation adjustment

---

## Humanities (History, Literature, Philosophy, Arts)

### Methodological Tradition
- Interpretive / hermeneutical approach
- Close reading, discourse analysis, archival research
- Conceptual/theoretical argumentation
- Historical contextualization

### Standards Differ Significantly
- Quantitative methods: generally not expected
- Effect sizes, statistical tests: NOT applicable
- Sample size: NOT applicable (different logic of evidence)
- Primary sources: manuscripts, archives, artworks, texts

### What Reviewers Should Check Instead
- Quality of close reading / textual analysis
- Historical contextualization adequacy
- Engagement with primary sources
- Coverage of secondary scholarship
- Originality of interpretation
- Logical coherence of argument
- Awareness of own interpretive position
- Citation style: Chicago/Turabian (footnotes/endnotes)

### Common Weaknesses
- Anachronism (applying modern frameworks without justification)
- Insufficient engagement with primary sources
- Paraphrase substituting for analysis
- Ignoring counterinterpretations in the field
- Overgeneralization from limited textual evidence

---

## Law (Legal Research)

### Methodological Tradition
- Doctrinal analysis (primary legal sources)
- Comparative law
- Socio-legal/empirical legal studies
- Theoretical jurisprudence

### Critical Checks
- Primary sources (cases, statutes, treaties) correctly cited
- Jurisdiction specified and consistently applied
- Comparative analysis methodology justified
- Legal argument logically sound
- Current law correctly stated (note: law changes)
- Policy arguments distinguished from legal arguments

### Citation Style
- OSCOLA (UK), Bluebook (US), or jurisdiction-specific

---

## Environmental & Earth Sciences

### Preferred Methodologies
- Field studies, remote sensing, modeling
- Long-term datasets, meta-analyses
- Experimental manipulation studies

### Critical Checks
- Spatial and temporal scale clearly defined
- Climate models: ensemble approaches, uncertainty quantification
- Species/ecosystem identifiers (Latin names)
- Coordinate systems and geodetic datums
- Data deposition in public repositories (PANGAEA, GBIF, etc.)
- IPCC scenario specifications (RCP/SSP numbers, not just "high emissions")

---

## Applied Linguistics & Language Studies

### Methodologies
- Corpus linguistics
- Discourse analysis
- Experimental psycholinguistics
- Ethnographic approaches
- Mixed methods increasingly common

### Critical Checks
- Corpus size and representativeness
- Inter-rater reliability for coding (κ ≥ 0.70)
- Participant L1 background reported
- Proficiency level assessed and reported (standardized tests)
- Elicitation instruments described
- Transcription conventions defined

---

## Scoring Adjustments for Field Conventions

When reviewing, always adjust expectations:

| Criterion | Adjustment |
|-----------|-----------|
| Qualitative sample size | Judge by saturation, not N |
| Humanities evidence | Interpret, not measure |
| Effect size requirement | Mandatory in social sciences; not applicable in humanities |
| IRB requirement | Always for human subjects regardless of field |
| Pre-registration | Standard in medicine/psychology; emerging elsewhere |
| Code availability | Expected in CS; increasingly expected in quantitative social science |
| Statistical testing | Expected for quantitative; not applicable for qualitative/humanities |

---

## Cross-Disciplinary Principles (Always Apply)

Regardless of field:
1. Claims must be supported by evidence appropriate to the field
2. Methods must be transparent and replicable (or interpretively auditable)
3. Limitations must be honestly acknowledged
4. Prior work must be engaged with fairly
5. Ethical approval/compliance must be documented
6. Contribution must be genuine and non-trivial
