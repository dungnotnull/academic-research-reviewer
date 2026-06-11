# Reference: Figure Audit Standards

> Adapted from and inspired by [Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

Used by: sub-skill figure-quality-auditor.md, sub-skill pre-submission-reviewer.md (Dimension 5)

---

## Universal Figure Rules

Every figure in an academic paper must satisfy these rules regardless of type:

| Rule | Description | Severity if Violated |
|------|-------------|---------------------|
| Vector format | Export as PDF, EPS, or SVG for diagrams. No raster (PNG, JPEG) for line art | CRITICAL |
| Font size | Minimum 8pt after scaling to column width. No tiny text in subfigures | MAJOR |
| Small canvas | Use compact canvas, not large canvas with tiny fonts | MAJOR |
| Color-blind safety | Use color-blind-safe palette (ColorBrewer Qualitative, Viridis for sequential). Always dual-encode with shape, pattern, or label | MAJOR |
| Self-contained caption | First sentence states the core finding. Caption readable without body text | MAJOR |
| Honest axis ranges | Axis ranges start at zero for bar charts. No truncated axes that exaggerate differences | CRITICAL if deceptive |
| No 3D effects | No 3D bar charts, 3D pie charts, or gratuitous 3D perspective | MAJOR |
| No chartjunk | No drop shadows, gradient fills (unless encoding continuous variable), heavy grid lines, cross-hatching decoration, redundant chart titles | MINOR |
| Legend clarity | Legend keys at most 6 entries. Group into categories if more needed | MINOR |

---

## Figure Type Design Paradigms

### Type 1: Motivated Example (Figure 1)

**Purpose**: Concrete example that reveals the problem and motivates the research. Appears on page 1 or top of page 2.

**Design paradigms**:
1. **Concrete-failure pattern**: Show a specific input where existing methods fail and the paper's method succeeds. Side-by-side comparison.
2. **Good-vs-bad pattern**: Show what the ideal output looks like vs. what current methods produce.

**Quality checks**:
- Uses a specific, real example (not a generic illustration)
- Reveals what goes wrong with existing approaches
- Is the same running example referenced in the Introduction
- Key elements are labelled with real names (not Module A, X, Y)
- Single-panel or well-organized multi-panel

**Common failures**:
- Generic illustration that does not reveal failure (CRITICAL)
- No running example that threads through the paper (MAJOR)
- Placeholder labels instead of real entity names (MINOR)

### Type 2: Solution Overview (Methodology)

**Purpose**: Architecture/framework diagram showing module structure and data flow. Inside the Methodology section.

**Design paradigms**:
1. **Pipeline diagram**: Sequential modules with arrows showing data flow
2. **Modular framework**: Parallel or hierarchical modules with input/output
3. **Comparison diagram**: Side-by-side showing improvement over baseline approach

**Quality checks**:
- Module labels match subsection titles in the Methodology (MAJOR if mismatch)
- Arrows show direction of data/control flow
- Not overly detailed (overview tells story; details in text)
- Consistent notation matching paper's notation section

**Common failures**:
- Labels do not match section titles (MAJOR)
- No clear data flow direction (MINOR)
- Too much implementation detail crammed into overview (MINOR)

### Type 3: Experimental Results

**Purpose**: Charts, tables, or plots showing quantitative comparisons. Inside Experiments section.

**Chart type matching**:
| Data Type | Recommended Chart Type |
|-----------|----------------------|
| Time-series | Line chart |
| Multi-method comparison | Grouped bar chart |
| Trade-off between two metrics | Scatter plot |
| Distribution | Box plot or violin plot |
| Confusion matrix | Heatmap |
| Ablation study | Grouped bar or table |

**Quality checks**:
- All relevant baselines are included and clearly distinguished
- Error bars or confidence intervals present where appropriate
- Main comparison table (Table 1) includes all metrics and methods
- Figure highlights the result that supports the paper's main claim
- Every figure/table is referenced in body text

**Common failures**:
- Missing key baseline (CRITICAL)
- Wrong chart type for data (MAJOR)
- No error bars on stochastic results (MAJOR)
- Results figure not referenced in text (MAJOR)

---

## Caption Quality Standards

For every figure and table:

| Check | Standard | Severity if Failed |
|-------|----------|-------------------|
| First sentence states finding | Caption begins with a sentence stating what the figure shows or the key takeaway | MAJOR |
| Self-contained | Caption provides enough context to understand without body text | MAJOR |
| Descriptive | Caption describes experiment, metrics, and setting (not just Results or Performance) | MINOR |
| Abbreviations defined | All abbreviations in caption defined on first use | MINOR |

---

## Tool Recommendations

| Figure Type | Primary Tool | Alternative | Rationale |
|-------------|-------------|-------------|-----------|
| Motivated Example | PowerPoint (draft), Figma (polish) | TikZ | Multi-icon layouts are easier in vector tools |
| Solution Overview | PowerPoint (draft), Figma (polish) | TikZ | Module diagrams need precise positioning |
| Experimental Results | Matplotlib + Seaborn | PGFPlots | Reusable scripts, consistent styling |
| LaTeX-integrated | TikZ or PGFPlots | Matplotlib with pgf backend | Native LaTeX rendering |

Best practice: maintain a plot_utils.py script for all experimental figures to ensure consistent styling.

---

## Color-Blind-Safe Palettes

| Palette | Use Case | Colors |
|---------|----------|--------|
| ColorBrewer Qualitative Set2 | Categorical data (up to 8 categories) | Pastel tones, distinguishable by all CVD types |
| Viridis | Sequential data (heatmap, gradient) | Perceptually uniform, CVD-safe |
| Wong palette | Print-friendly categorical | Blue, orange, yellow, red, black, grey |

Always pair color with shape, pattern, or label for dual encoding. Never rely on color alone.

---

## Quality Checklist (Pre-Submission)

- [ ] All figures in vector format (PDF/EPS/SVG for diagrams)
- [ ] All text in figures at least 8pt after scaling
- [ ] Color-blind-safe palette used throughout
- [ ] Every caption starts with a finding sentence
- [ ] All axes labeled with units
- [ ] No truncated axes that exaggerate differences
- [ ] No 3D effects or chartjunk
- [ ] Legend entries at most 6 per figure
- [ ] Every figure/table referenced in body text
- [ ] Running example appears in at least one figure
- [ ] Module labels in overview figure match section titles
