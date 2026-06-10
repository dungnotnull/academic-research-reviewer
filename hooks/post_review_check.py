#!/usr/bin/env python3
"""
Academic Research Reviewer — Post-Review Quality Hook
Validates the generated review for completeness and quality.

Usage:
    python hooks/post_review_check.py --review-dir ./review-output
"""

import argparse
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    'REVIEW_REPORT.md',
    'SCORECARD.md',
    'CRITICAL_ISSUES.md',
    'REVISION_CHECKLIST.md',
    'REVIEWER_COMMENTS.md',
]

FILE_CHECKS = {
    'REVIEW_REPORT.md': [
        (r'Final Score', 'Missing final score'),
        (r'(ACCEPT|REJECT|REVISIONS)', 'Missing decision verdict'),
        (r'Phase \d+:', 'Missing phase-by-phase review'),
        (r'(CRITICAL|MAJOR|MINOR)', 'Missing issue severity labels'),
    ],
    'SCORECARD.md': [
        (r'\d+\.\d+\s*/\s*10', 'Missing numerical score'),
        (r'(ACCEPT|REJECT|REVISIONS)', 'Missing verdict'),
        (r'\[■+░*\]', 'Missing visual score bars'),
        (r'STRONGEST|WEAKEST', 'Missing dimension extremes'),
    ],
    'CRITICAL_ISSUES.md': [
        (r'(CRITICAL|MAJOR)-\d+', 'Missing numbered issue codes'),
        (r'Location:', 'Missing issue location references'),
        (r'Required fix:', 'Missing fix directions'),
    ],
    'REVISION_CHECKLIST.md': [
        (r'- \[ \]', 'No checklist items found'),
        (r'PRIORITY', 'Missing priority levels'),
        (r'Effort Summary', 'Missing effort summary table'),
    ],
    'REVIEWER_COMMENTS.md': [
        (r'Summary Assessment', 'Missing summary assessment'),
        (r'Comment \d+', 'Missing numbered comments'),
        (r'Recommendation', 'Missing recommendation section'),
    ],
}

PLACEHOLDER_PATTERN = re.compile(r'\[AI agent (inserts?|completes?|summarizes?|fills?)\b', re.IGNORECASE)
INCOMPLETE_PATTERN = re.compile(r'(TODO|TBD|PLACEHOLDER|\[INSERT\]|\[TBC\])', re.IGNORECASE)


def check_review(review_dir: Path) -> dict:
    results = {'missing_files': [], 'file_checks': {}, 'warnings': [], 'passed': False}

    for fname in REQUIRED_FILES:
        if not (review_dir / fname).exists():
            results['missing_files'].append(fname)

    total_checks, passed_checks = 0, 0

    for fname, checks in FILE_CHECKS.items():
        fpath = review_dir / fname
        if not fpath.exists():
            continue
        content = fpath.read_text(encoding='utf-8', errors='replace')
        file_results = []
        total_checks += len(checks)

        for pattern, fail_msg in checks:
            if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
                file_results.append(('PASS', f"Found: {pattern}"))
                passed_checks += 1
            else:
                file_results.append(('FAIL', fail_msg))

        placeholder_count = len(PLACEHOLDER_PATTERN.findall(content))
        if placeholder_count > 0:
            file_results.append(('WARN', f"{placeholder_count} placeholder(s) still present — AI review incomplete"))
            results['warnings'].append(f"{fname}: {placeholder_count} AI placeholders not filled")

        incomplete_count = len(INCOMPLETE_PATTERN.findall(content))
        if incomplete_count > 0:
            file_results.append(('WARN', f"{incomplete_count} TODO/TBD marker(s) found"))

        results['file_checks'][fname] = file_results

    pct = round(100 * passed_checks / total_checks) if total_checks > 0 else 0
    results.update({
        'quality_score': passed_checks, 'max_score': total_checks,
        'quality_pct': pct,
        'passed': len(results['missing_files']) == 0 and pct >= 75 and
                  not any('placeholder' in w.lower() for w in results['warnings'])
    })
    return results


def main():
    parser = argparse.ArgumentParser(description='Post-Review Quality Check')
    parser.add_argument('--review-dir', required=True)
    parser.add_argument('--verbose', '-v', action='store_true')
    args = parser.parse_args()

    review_dir = Path(args.review_dir)
    use_color = sys.stdout.isatty()
    C = {'G': '\033[92m', 'Y': '\033[93m', 'R': '\033[91m', 'B': '\033[1m', 'X': '\033[0m'} if use_color else {k: '' for k in 'GYRBX'}

    print(f"\n🎓 Academic Research Reviewer — Post-Review Quality Check")
    print(f"{'─' * 55}")

    results = check_review(review_dir)

    if results['missing_files']:
        print(f"\n{C['R']}❌ Missing files:{C['X']}")
        for f in results['missing_files']:
            print(f"   • {f}")
    else:
        print(f"\n{C['G']}✅ All 5 required review files present{C['X']}")

    for fname, checks in results['file_checks'].items():
        fails = [m for lvl, m in checks if lvl == 'FAIL']
        warns = [m for lvl, m in checks if lvl == 'WARN']
        passes = sum(1 for lvl, _ in checks if lvl == 'PASS')
        total = sum(1 for lvl, _ in checks if lvl in ('PASS', 'FAIL'))
        status = f"{C['R']}❌{C['X']}" if fails else (f"{C['Y']}⚠️ {C['X']}" if warns else f"{C['G']}✅{C['X']}")
        print(f"\n  {status} {C['B']}{fname}{C['X']}  ({passes}/{total} checks passed)")
        if args.verbose or fails or warns:
            for lvl, msg in checks:
                if lvl == 'FAIL': print(f"       {C['R']}✗{C['X']} {msg}")
                elif lvl == 'WARN': print(f"       {C['Y']}⚠{C['X']} {msg}")
                elif lvl == 'PASS' and args.verbose: print(f"       {C['G']}✓{C['X']} {msg}")

    pct = results['quality_pct']
    color = C['G'] if pct >= 80 else C['Y'] if pct >= 60 else C['R']
    print(f"\n{'─' * 55}")
    print(f"Quality Score: {color}{C['B']}{results['quality_score']}/{results['max_score']} ({pct}%){C['X']}")
    if results['warnings']:
        print(f"\n{C['Y']}Warnings:{C['X']}")
        for w in results['warnings']:
            print(f"  • {w}")
    print(f"\n{'─' * 55}")
    if results['passed']:
        print(f"{C['G']}✅ Review PASSED quality check — ready for delivery{C['X']}")
    else:
        print(f"{C['Y']}⚠️  Review INCOMPLETE — fill all AI placeholders and fix failures{C['X']}")
    print()
    sys.exit(0 if results['passed'] else 1)


if __name__ == '__main__':
    main()
