# Sub-Skill: Figure Quality Auditor

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

## Purpose
Audit the quality of figures and visualizations in an academic paper against professional standards for top-venue publication. This phase checks format, readability, accessibility, caption quality, and design paradigm appropriateness for each of the three core figure types: motivated example, solution overview, and experimental results.

**Trigger**: User asks to check figure quality, audit visualizations, review charts for submission readiness, or when figures look unprofessional.

**Not for**: Designing new figures from scratch (that is a creation task), or reviewing text-only manuscripts without figures.

---

## Step 1: Figure Inventory and Classification

List every figure in the paper and classify each:

| Figure Type | Definition | Typical Location |
|-------------|-----------|-----------------|
| **Motivated Example** (Figure 1) | Concrete example that reveals the problem and motivates the research | Page 1 or top of page 2 |
| **Solution Overview** (inside Methodology) | Architecture/framework diagram showing module structure | Methodology section |
| **Experimental Results** (inside Experiments) | Charts, tables, or plots showing quantitative comparisons | Experiments section |
| **Supporting** | Ablation studies, case studies, qualitative examples, appendix figures | Throughout or appendix |

Every paper should have at least a Motivated Example (Figure 1) and Experimental Results. The Solution Overview is expected for Technique papers. Flag if any core figure type is missing.

| Check | Severity if Failed |
|-------|-------------------|
| No motivated example figure | CRITICAL (for Technique/Benchmark papers) |
| No solution overview figure (Technique papers) | MAJOR |
| No experimental results figure | CRITICAL |
| More than 8 figures in a conference paper | MINOR (consider consolidation) |

---

## Step 2: Universal Figure Quality Audit

Apply to every figure in the paper. See references/figure-audit-reference.md for detailed rules.

| Rule | Description | Severity if Violated |
|------|-------------|---------------------|
| Vector format | Export as PDF, EPS, or SVG. No raster images (PNG, JPEG) for diagrams | CRITICAL |
| Font size | Minimum 8pt after scaling to column width. No tiny text in subfigures | MAJOR |
| Small canvas | Use compact canvas, not large canvas with tiny fonts | MAJOR |
| Color-blind safety | Use color-blind-safe palette (ColorBrewer Qualitative, Viridis). No color-only encoding; always dual-encode (shape, pattern, label) | MAJOR |
| Self-contained caption | First sentence of caption states the core finding. Caption readable without body text | MAJOR |
| Honest axis ranges | Axis ranges start at zero (bar charts) or show full data range. No truncated axes that exaggerate differences | CRITICAL |
| No 3D effects | No 3D bar charts, 3D pie charts, or gratuitous 3D perspective | MAJOR |
| No chartjunk | No drop shadows, gradient fills (unless encoding a continuous variable), heavy grid lines, cross-hatching decoration, or redundant chart titles | MINOR |
| Legend clarity | Legend keys at most 6 entries. If more, group into categories | MINOR |

---

## Step 3: Motivated Example Figure Audit

For the paper\'s Figure 1 (or equivalent motivated example):

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Concrete example | Uses a specific, real example, not a generic illustration | CRITICAL |
| Failure-revealing | Shows what goes wrong with existing approaches, not just what works | MAJOR |
| Same running example | Is the same example referenced in Introduction Paragraph 1? | MAJOR |
| Labels and annotations | Key elements are labelled with real names, not Module A/X/Y | MINOR |
| Single-panel or well-organized multi-panel | Multi-panel figures have clear spatial relationship | MINOR |

---

## Step 4: Solution Overview Figure Audit

For the methodology framework diagram:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Labels match section titles | Module names in the figure match subsection titles in Methodology | MAJOR |
| Clear module structure | Each module is a distinct block with input/output arrows | MINOR |
| Data flow visible | Arrows show the direction of data/control flow | MINOR |
| No unnecessary detail | The overview figure tells the story; implementation details belong in section text, not in the figure | MINOR |
| Consistent notation | Symbols and abbreviations match the paper\'s notation section | MAJOR |

---

## Step 5: Experimental Results Figure Audit

For all experimental figures:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| Chart type matches data | Time-series uses line charts, multi-method comparison uses grouped bars, trade-offs use scatter plots | MAJOR |
| Baselines present | Key baselines are included and clearly distinguished | MAJOR |
| Error bars or confidence intervals | Present where appropriate; absent without justification | MAJOR |
| Table 1 completeness | Main comparison table includes all relevant methods and metrics | CRITICAL if missing key baseline |
| Highlighting of main claim | The figure or table highlights the result that supports the paper\'s main claim | MINOR |
| Figure/table cross-reference | Every figure and table is referenced in the body text | MAJOR |

---

## Step 6: Caption Quality Audit

For every figure and table:

| Check | Description | Severity if Failed |
|-------|-------------|-------------------|
| First sentence states finding | Caption begins with a sentence that states what the figure shows or what the key takeaway is | MAJOR |
| Self-contained | Caption provides enough context to understand the figure without reading the body | MAJOR |
| Descriptive | Caption describes the experiment, metrics, and setting (not just Results or Performance) | MINOR |
| Abbreviations defined | All abbreviations in the caption are defined on first use | MINOR |

---

## Step 7: Output

`
FIGURE QUALITY AUDIT REPORT

1. FIGURE INVENTORY
   | # | Figure | Type | Location |
   |---|--------|------|----------|
   | 1 | ... | Motivated Example / Solution Overview / Experimental / Supporting | ... |

2. UNIVERSAL QUALITY AUDIT
   | Figure | Vector | Font Size | Color-Blind | Caption | Axes | No Junk | Overall |
   |--------|--------|-----------|-------------|---------|------|----------|---------|
   | Fig 1 | Y/N | Y/N | Y/N | Y/N | Y/N | Y/N | Pass/Fail |

3. MOTIVATED EXAMPLE AUDIT (Figure 1)
   | Check | Status | Notes |
   |-------|--------|-------|
   | Concrete example | ... | ... |
   | Failure-revealing | ... | ... |
   | Same running example | ... | ... |
   | Labels | ... | ... |

4. SOLUTION OVERVIEW AUDIT
   | Check | Status | Notes |
   |-------|--------|-------|
   | Labels match sections | ... | ... |
   | Clear module structure | ... | ... |
   | Data flow visible | ... | ... |

5. EXPERIMENTAL RESULTS AUDIT
   | Check | Status | Notes |
   |-------|--------|-------|
   | Chart type matches data | ... | ... |
   | Baselines present | ... | ... |
   | Error bars/confidence intervals | ... | ... |
   | Table 1 completeness | ... | ... |

6. CAPTION QUALITY AUDIT
   | Figure | Finding Sentence | Self-Contained | Descriptive | Overall |
   |--------|-----------------|----------------|-------------|---------|
   | Fig 1 | Y/N | Y/N | Y/N | Pass/Fail |

7. SEVERITY SUMMARY
   - CRITICAL: [n]
   - MAJOR: [n]
   - MINOR: [n]
   - SUGGESTION: [n]
   - Top three figure fixes: ...
`
