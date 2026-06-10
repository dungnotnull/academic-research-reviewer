#!/usr/bin/env python3
"""
Academic Research Reviewer — Score Calculator & Report Generator
Computes weighted scores and generates all 5 output documents.

Usage:
    python scripts/generate_review.py --scores scores.json --output-dir ./review-output
    python scripts/generate_review.py --scores scores.json --title "My Thesis" --level phd
"""

import argparse
import json
import sys
from pathlib import Path
from datetime import datetime


# ─── Weights ─────────────────────────────────────────────────────────────────

WEIGHTS = {
    'phd': {
        'research_problem':    0.15,
        'literature_review':   0.12,
        'theoretical_framework': 0.10,
        'methodology':         0.20,
        'data_analysis':       0.15,
        'results':             0.08,
        'discussion':          0.10,
        'conclusions':         0.05,
        'writing':             0.03,
        'ethics':              0.02,
    },
    'masters': {
        'research_problem':    0.12,
        'literature_review':   0.14,
        'theoretical_framework': 0.10,
        'methodology':         0.20,
        'data_analysis':       0.15,
        'results':             0.08,
        'discussion':          0.10,
        'conclusions':         0.06,
        'writing':             0.03,
        'ethics':              0.02,
    }
}

DIMENSION_NAMES = {
    'research_problem':      'Research Problem & Significance',
    'literature_review':     'Literature Review Quality',
    'theoretical_framework': 'Theoretical Framework',
    'methodology':           'Research Methodology',
    'data_analysis':         'Data Quality & Analysis',
    'results':               'Results Presentation',
    'discussion':            'Discussion & Interpretation',
    'conclusions':           'Conclusions & Contributions',
    'writing':               'Academic Writing & Structure',
    'ethics':                'Ethics & Research Integrity',
}

VERDICTS = [
    (9.0, 10.0, 'ACCEPT', '🟢'),
    (7.5,  8.9, 'ACCEPT WITH MINOR REVISIONS', '🟡'),
    (6.0,  7.4, 'MAJOR REVISIONS REQUIRED', '🟠'),
    (4.0,  5.9, 'REJECT AND RESUBMIT', '🔴'),
    (0.0,  3.9, 'REJECT', '💀'),
]

BAR_CHARS = 10


def score_bar(score: float, max_score: float = 10.0) -> str:
    filled = int(round(score / max_score * BAR_CHARS))
    return '■' * filled + '░' * (BAR_CHARS - filled)


def get_verdict(score: float) -> tuple:
    for low, high, label, icon in VERDICTS:
        if low <= score <= high:
            return label, icon
    return 'REJECT', '💀'


def compute_weighted_score(scores: dict, level: str) -> dict:
    weights = WEIGHTS[level]
    total, breakdown = 0.0, {}

    for dim, weight in weights.items():
        raw = scores.get(dim, 0)
        weighted = raw * weight
        total += weighted
        breakdown[dim] = {
            'raw': raw,
            'weight': weight,
            'weighted': round(weighted, 3),
            'name': DIMENSION_NAMES[dim],
        }

    label, icon = get_verdict(total)
    return {
        'total': round(total, 2),
        'verdict': label,
        'verdict_icon': icon,
        'breakdown': breakdown,
        'strongest': max(breakdown, key=lambda d: breakdown[d]['raw']),
        'weakest': min(breakdown, key=lambda d: breakdown[d]['raw']),
    }


def apply_overrides(score_result: dict, issues: list) -> dict:
    """Apply automatic score caps based on critical issues."""
    caps = []
    for issue in issues:
        if issue.get('severity') != 'CRITICAL':
            continue
        code = issue.get('code', '')
        if code in ('ETHICS-NO-IRB', 'DATA-FABRICATION', 'STATS-IMPOSSIBLE'):
            caps.append((3.9, "Ethics violation / data integrity"))
        elif code in ('CAUSAL-CORRELATION', 'RQ-NOT-ANSWERED'):
            caps.append((5.9, f"Fatal flaw: {issue.get('description', code)}"))

    if caps:
        min_cap, reason = min(caps, key=lambda x: x[0])
        if score_result['total'] > min_cap:
            score_result['original_total'] = score_result['total']
            score_result['total'] = min_cap
            score_result['cap_applied'] = reason
            label, icon = get_verdict(min_cap)
            score_result['verdict'] = label
            score_result['verdict_icon'] = icon

    return score_result


# ─── Output Generators ───────────────────────────────────────────────────────

def generate_scorecard(score_result: dict, meta: dict, output_dir: Path):
    level = meta.get('level', 'PhD')
    title = meta.get('title', 'Untitled Paper')
    date = datetime.now().strftime('%Y-%m-%d')

    lines = [
        f"# Review Scorecard\n",
        f"**Paper:** {title}  ",
        f"**Level:** {level}  ",
        f"**Date:** {date}  \n",
        "---\n",
        "## Dimension Scores\n",
        "| # | Dimension | Score | Bar | Weight | Weighted |",
        "|---|-----------|-------|-----|--------|---------|",
    ]

    for i, (dim, data) in enumerate(score_result['breakdown'].items(), 1):
        bar = score_bar(data['raw'])
        lines.append(
            f"| {i} | {data['name']} | {data['raw']:.1f}/10 | `{bar}` | "
            f"{data['weight']*100:.0f}% | {data['weighted']:.2f} |"
        )

    total = score_result['total']
    verdict = score_result['verdict']
    icon = score_result['verdict_icon']

    lines += [
        "",
        "---\n",
        "## Visual Score Profile\n",
        "```",
    ]
    for dim, data in score_result['breakdown'].items():
        bar = score_bar(data['raw'])
        marker = " ← WEAKEST" if dim == score_result['weakest'] else (
                 " ← STRONGEST" if dim == score_result['strongest'] else "")
        lines.append(f"{data['name'][:30]:<30} [{bar}] {data['raw']:.1f}{marker}")

    lines += [
        "```\n",
        f"## Final Result\n",
        f"| | |",
        f"|---|---|",
        f"| **Total Weighted Score** | **{total:.2f} / 10.0** |",
        f"| **Verdict** | {icon} **{verdict}** |",
        f"| **Strongest Dimension** | {DIMENSION_NAMES[score_result['strongest']]} ({score_result['breakdown'][score_result['strongest']]['raw']:.1f}/10) |",
        f"| **Weakest Dimension** | {DIMENSION_NAMES[score_result['weakest']]} ({score_result['breakdown'][score_result['weakest']]['raw']:.1f}/10) |",
    ]

    if 'cap_applied' in score_result:
        lines += [
            f"\n> ⚠️ **Score Cap Applied**: Original score was {score_result['original_total']:.2f}. "
            f"Capped to {total:.2f} due to: {score_result['cap_applied']}",
        ]

    (output_dir / 'SCORECARD.md').write_text('\n'.join(lines))
    print("✅ SCORECARD.md")


def generate_critical_issues(issues: list, meta: dict, output_dir: Path):
    title = meta.get('title', 'Untitled Paper')
    date = datetime.now().strftime('%Y-%m-%d')

    critical = [i for i in issues if i.get('severity') == 'CRITICAL']
    major = [i for i in issues if i.get('severity') == 'MAJOR']

    lines = [
        f"# Critical & Major Issues\n",
        f"**Paper:** {title}  ",
        f"**Date:** {date}  ",
        f"**Total Action Items:** {len(critical) + len(major)} ({len(critical)} Critical + {len(major)} Major)\n",
        "---\n",
    ]

    if critical:
        lines += [f"## 🔴 CRITICAL ISSUES — Fix Before Any Submission\n",
                  f"*These issues must be resolved before submission. They represent fatal flaws.*\n"]
        for i, issue in enumerate(critical, 1):
            lines += [
                f"### CRITICAL-{i:03d}: {issue.get('title', 'Untitled Issue')}",
                f"**Phase:** {issue.get('phase', '—')}  ",
                f"**Location:** {issue.get('location', 'Not specified')}  ",
                f"**Issue:** {issue.get('description', '—')}  ",
                f"**Why it matters:** {issue.get('impact', '—')}  ",
                f"**Required fix:** {issue.get('fix', '—')}  \n",
            ]
    else:
        lines.append("## 🔴 CRITICAL ISSUES\n\n*No critical issues detected.* ✅\n")

    if major:
        lines += [f"## 🟠 MAJOR ISSUES — Must Address in Revision\n"]
        for i, issue in enumerate(major, 1):
            lines += [
                f"### MAJOR-{i:03d}: {issue.get('title', 'Untitled Issue')}",
                f"**Phase:** {issue.get('phase', '—')} | **Location:** {issue.get('location', '—')}  ",
                f"**Issue:** {issue.get('description', '—')}  ",
                f"**Required fix:** {issue.get('fix', '—')}  \n",
            ]

    (output_dir / 'CRITICAL_ISSUES.md').write_text('\n'.join(lines))
    print("✅ CRITICAL_ISSUES.md")


def generate_revision_checklist(issues: list, score_result: dict, meta: dict, output_dir: Path):
    title = meta.get('title', 'Untitled Paper')
    verdict = score_result['verdict']

    critical = [i for i in issues if i.get('severity') == 'CRITICAL']
    major = [i for i in issues if i.get('severity') == 'MAJOR']
    minor = [i for i in issues if i.get('severity') == 'MINOR']
    suggestions = [i for i in issues if i.get('severity') == 'SUGGESTION']

    effort_map = {
        'ACCEPT': 'Minimal',
        'ACCEPT WITH MINOR REVISIONS': 'Light',
        'MAJOR REVISIONS REQUIRED': 'Substantial',
        'REJECT AND RESUBMIT': 'Major Overhaul',
        'REJECT': 'Fundamental Rework',
    }

    lines = [
        f"# Author Revision Checklist\n",
        f"**Paper:** {title}  ",
        f"**Verdict:** {score_result['verdict_icon']} {verdict}  ",
        f"**Estimated Revision Effort:** {effort_map.get(verdict, 'Unknown')}  \n",
        "---\n",
    ]

    if critical:
        lines.append("## ⛔ PRIORITY 1 — Critical (No Submission Without These)\n")
        for i, issue in enumerate(critical, 1):
            lines.append(f"- [ ] **CRITICAL-{i:03d}**: {issue.get('title', issue.get('description', ''))[:100]}")
        lines.append("")

    if major:
        lines.append("## 🔴 PRIORITY 2 — Major (Must Address)\n")
        for i, issue in enumerate(major, 1):
            lines.append(f"- [ ] **MAJOR-{i:03d}**: {issue.get('title', issue.get('description', ''))[:100]}")
        lines.append("")

    if minor:
        lines.append("## 🟡 PRIORITY 3 — Minor (Should Fix)\n")
        for i, issue in enumerate(minor, 1):
            lines.append(f"- [ ] **MINOR-{i:03d}**: {issue.get('title', issue.get('description', ''))[:100]}")
        lines.append("")

    if suggestions:
        lines.append("## 🟢 PRIORITY 4 — Suggestions (Consider)\n")
        for i, sug in enumerate(suggestions, 1):
            lines.append(f"- [ ] **SUG-{i:03d}**: {sug.get('title', sug.get('description', ''))[:100]}")
        lines.append("")

    # Summary table
    lines += [
        "---\n",
        "## Effort Summary\n",
        "| Priority | Count | Est. Days |",
        "|----------|-------|-----------|",
        f"| Critical | {len(critical)} | {len(critical) * 3} |",
        f"| Major | {len(major)} | {len(major) * 1} |",
        f"| Minor | {len(minor)} | {round(len(minor) * 0.5)} |",
        f"| **Total** | **{len(issues)}** | **{len(critical)*3 + len(major) + round(len(minor)*0.5)} days** |\n",
        "---\n",
        "## Pre-Submission Final Check\n",
        "- [ ] All CRITICAL issues resolved",
        "- [ ] Response to reviewer document prepared",
        "- [ ] All MAJOR issues addressed (or explained in response)",
        "- [ ] Grammar and spell-check completed",
        "- [ ] Citation format checked for consistency",
        "- [ ] All figures/tables numbered and titled",
        "- [ ] Word count within target range",
        "- [ ] Ethics declarations complete",
    ]

    (output_dir / 'REVISION_CHECKLIST.md').write_text('\n'.join(lines))
    print("✅ REVISION_CHECKLIST.md")


def generate_reviewer_comments(issues: list, score_result: dict, meta: dict, output_dir: Path):
    title = meta.get('title', 'Untitled Paper')
    level = meta.get('level', 'PhD')
    date = datetime.now().strftime('%Y-%m-%d')
    verdict = score_result['verdict']
    total = score_result['total']

    critical = [i for i in issues if i.get('severity') == 'CRITICAL']
    major = [i for i in issues if i.get('severity') == 'MAJOR']
    minor = [i for i in issues if i.get('severity') in ('MINOR', 'SUGGESTION')]

    # Map verdict to reviewer recommendation
    rec_map = {
        'ACCEPT': 'Accept',
        'ACCEPT WITH MINOR REVISIONS': 'Minor Revisions',
        'MAJOR REVISIONS REQUIRED': 'Major Revisions',
        'REJECT AND RESUBMIT': 'Reject',
        'REJECT': 'Reject',
    }

    strongest_dim = DIMENSION_NAMES[score_result['strongest']]
    weakest_dim = DIMENSION_NAMES[score_result['weakest']]

    lines = [
        f"# Reviewer Comments\n",
        f"**Paper:** {title}  ",
        f"**Level:** {level}  ",
        f"**Date:** {date}  ",
        f"**Score:** {total:.2f}/10.0  \n",
        "---\n",
        "## Summary Assessment\n",
        f"This {level}-level submission addresses a topic with acknowledged relevance to the field. "
        f"The paper demonstrates notable strength in {strongest_dim.lower()}, "
        f"reflecting [summarize genuine strength here]. "
        f"However, the submission has significant concerns—most prominently in {weakest_dim.lower()}—"
        f"that must be addressed before it can be considered suitable for [acceptance/publication].\n",
        f"The overall evaluation yields a score of {total:.2f}/10.0. "
        f"My recommendation is: **{rec_map.get(verdict, verdict)}**.\n",
        "---\n",
    ]

    if critical or major:
        lines.append("## Major Comments\n")
        all_significant = critical + major
        for i, issue in enumerate(all_significant, 1):
            sev = '(Critical)' if issue.get('severity') == 'CRITICAL' else '(Major)'
            phase = issue.get('phase', '')
            loc = issue.get('location', '')
            lines += [
                f"**Comment {i}** — {phase} {sev}",
                f"*Location: {loc}*\n",
                issue.get('description', ''),
                f"\n*The reviewer requests that the author {issue.get('fix', 'address this concern')}.*\n",
            ]

    if minor:
        lines.append("## Minor Comments\n")
        for i, issue in enumerate(minor, 1):
            loc = issue.get('location', 'See paper')
            lines += [
                f"**Comment M{i}** ({loc}):  ",
                issue.get('description', '') + '\n',
            ]

    lines += [
        "---\n",
        "## Recommendation\n",
        f"Based on the evaluation above, I recommend: **{rec_map.get(verdict, verdict)}**\n",
    ]

    if critical:
        lines.append(f"The most critical issues requiring attention are Comments {', '.join(str(i) for i in range(1, min(4, len(critical)+1)))}. These represent fundamental concerns that affect the validity of the work.")

    if verdict in ('MAJOR REVISIONS REQUIRED', 'ACCEPT WITH MINOR REVISIONS'):
        lines.append("\nIf these concerns are satisfactorily addressed in revision, the paper has potential to make a meaningful contribution to the field.")
    elif verdict in ('REJECT AND RESUBMIT', 'REJECT'):
        lines.append("\nIn its current form, the submission does not meet the minimum standards required. A substantial revision addressing the fundamental methodological and conceptual concerns outlined above would be necessary before resubmission could be considered.")

    (output_dir / 'REVIEWER_COMMENTS.md').write_text('\n'.join(lines))
    print("✅ REVIEWER_COMMENTS.md")


def generate_review_report_template(score_result: dict, meta: dict, output_dir: Path):
    """Generate the main REVIEW_REPORT.md template."""
    title = meta.get('title', 'Untitled Paper')
    level = meta.get('level', 'PhD')
    date = datetime.now().strftime('%Y-%m-%d')
    total = score_result['total']
    verdict = score_result['verdict']
    icon = score_result['verdict_icon']

    lines = [
        f"# Academic Research Review Report\n",
        f"**Paper:** {title}  ",
        f"**Level:** {level}  ",
        f"**Field:** {meta.get('field', 'Not specified')}  ",
        f"**Review Date:** {date}  \n",
        "---\n",
        "## Executive Summary\n",
        f"*[AI agent completes this section after all phases are run.]*\n",
        f"**Final Score:** {total:.2f} / 10.0  ",
        f"**Decision:** {icon} **{verdict}**\n",
        "---\n",
        "## Dimension Scores\n",
        "| # | Dimension | Score | Weight | Weighted |",
        "|---|-----------|-------|--------|---------|",
    ]

    for i, (dim, data) in enumerate(score_result['breakdown'].items(), 1):
        lines.append(f"| {i} | {data['name']} | {data['raw']:.1f}/10 | {data['weight']*100:.0f}% | {data['weighted']:.2f} |")

    lines += [
        f"\n**Total Weighted Score: {total:.2f} / 10.0**\n",
        "---\n",
        "## Phase-by-Phase Review\n",
    ]

    for phase_num, (dim, data) in enumerate(score_result['breakdown'].items(), 1):
        lines += [
            f"### Phase {phase_num}: {data['name']} — Score: {data['raw']:.1f}/10\n",
            "*[AI agent inserts detailed findings from this phase here.]*\n",
        ]

    lines += [
        "---\n",
        "## Overall Verdict\n",
        f"**Score:** {total:.2f} / 10.0  ",
        f"**Decision:** {icon} {verdict}\n",
        "*[AI agent inserts full verdict justification here.]*\n",
    ]

    (output_dir / 'REVIEW_REPORT.md').write_text('\n'.join(lines))
    print("✅ REVIEW_REPORT.md")


def main():
    parser = argparse.ArgumentParser(description='Academic Review Score Calculator & Report Generator')
    parser.add_argument('--scores', help='JSON file with dimension scores (1-10 each)')
    parser.add_argument('--output-dir', default='./review-output', help='Output directory')
    parser.add_argument('--title', default='Paper Under Review', help='Paper title')
    parser.add_argument('--level', default='phd', choices=['phd', 'masters'], help='Academic level')
    parser.add_argument('--field', default='Not specified', help='Academic field')
    parser.add_argument('--demo', action='store_true', help='Run with example scores')
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    meta = {'title': args.title, 'level': args.level.upper(), 'field': args.field}

    if args.demo:
        # Example scores for demonstration
        scores = {
            'research_problem': 7.5, 'literature_review': 5.5,
            'theoretical_framework': 6.0, 'methodology': 4.0,
            'data_analysis': 4.5, 'results': 7.0,
            'discussion': 5.5, 'conclusions': 6.5,
            'writing': 7.5, 'ethics': 9.0,
        }
        issues = [
            {'severity': 'CRITICAL', 'phase': 'Phase 4: Methodology', 'code': 'METH-001',
             'title': 'Cross-sectional design used for causal claims',
             'location': 'Section 3.1, paragraph 2',
             'description': 'The study uses a cross-sectional survey design but Discussion section repeatedly claims causal relationships between variables.',
             'impact': 'Causal claims cannot be made from cross-sectional data. This invalidates the central contribution.',
             'fix': 'Reframe all causal language as correlational or use temporal precedence argument if panel data available.'},
            {'severity': 'MAJOR', 'phase': 'Phase 3: Literature Review', 'code': 'LR-001',
             'title': 'Confirmatory bias in literature coverage',
             'location': 'Chapter 2, throughout',
             'description': 'The literature review cites only studies supporting the proposed model. At least 4 published studies contradicting H2 are absent.',
             'impact': 'Creates appearance of one-sided evidence base.',
             'fix': 'Identify and include contradictory evidence; explain discrepancies theoretically.'},
            {'severity': 'MINOR', 'phase': 'Phase 6: Writing', 'code': 'WRITE-001',
             'title': 'Colloquial language in Results section',
             'location': 'Section 4.2, paragraph 1',
             'description': 'Use of "a lot of" and "pretty significant" are inappropriate for academic register.',
             'fix': 'Replace with precise academic language.'},
        ]
    elif args.scores:
        data = json.loads(Path(args.scores).read_text())
        scores = data.get('scores', {})
        issues = data.get('issues', [])
    else:
        print("❌ Provide --scores file or use --demo", file=sys.stderr)
        sys.exit(1)

    print(f"\n🎓 Academic Research Reviewer — Report Generator")
    print(f"{'─' * 50}")
    print(f"Title: {args.title}")
    print(f"Level: {args.level.upper()}")
    print(f"Output: {output_dir}\n")

    score_result = compute_weighted_score(scores, args.level)
    score_result = apply_overrides(score_result, issues)

    print(f"📊 Weighted Score: {score_result['total']:.2f}/10.0")
    print(f"🎯 Verdict: {score_result['verdict_icon']} {score_result['verdict']}\n")

    generate_review_report_template(score_result, meta, output_dir)
    generate_scorecard(score_result, meta, output_dir)
    generate_critical_issues(issues, meta, output_dir)
    generate_revision_checklist(issues, score_result, meta, output_dir)
    generate_reviewer_comments(issues, score_result, meta, output_dir)

    # Save score result
    (output_dir / 'score_result.json').write_text(json.dumps(score_result, indent=2))

    print(f"\n✅ All 5 review documents generated in: {output_dir}/")


if __name__ == '__main__':
    main()
