#!/usr/bin/env python3
"""
Academic Research Reviewer — Pre-Submission Hook
Validates input before the AI agent starts the full review workflow.

Usage:
    python hooks/pre_submission_check.py --input paper.txt --level phd
"""

import argparse
import re
import sys
from pathlib import Path


MIN_WORDS_MASTERS = 8000
MIN_WORDS_PHD = 15000
MAX_WORDS_ARTICLE = 12000

REQUIRED_SECTIONS_THESIS = ['abstract', 'introduction', 'methodology', 'results', 'conclusion', 'references']
REQUIRED_SECTIONS_ARTICLE = ['abstract', 'introduction', 'method', 'results', 'discussion', 'references']

SECTION_SIGNALS = {
    'abstract':      [r'\babstract\b', r'\bsummary\b'],
    'introduction':  [r'\bintroduction\b', r'\bbackground\b'],
    'literature':    [r'\bliterature review\b', r'\brelated work\b', r'\btheoretical background\b'],
    'methodology':   [r'\bmethodology\b', r'\bmethod\b', r'\bresearch design\b', r'\bmaterials and methods\b'],
    'results':       [r'\bresults?\b', r'\bfindings\b'],
    'discussion':    [r'\bdiscussion\b'],
    'conclusion':    [r'\bconclusion\b', r'\bconcluding\b'],
    'references':    [r'\breferences?\b', r'\bbibliography\b'],
}

ENCODING_ISSUES = re.compile(r'[^\x00-\x7F]{3,}')
FORMULA_ARTIFACTS = re.compile(r'\$[^\$]{1,50}\$|\\\([^\)]{1,50}\\\)')


def check_input(path: Path, level: str) -> list:
    issues = []

    if not path.exists():
        issues.append(('ERROR', f"File not found: {path}"))
        return issues

    size = path.stat().st_size
    if size < 1000:
        issues.append(('ERROR', f"File too small ({size} bytes) — likely incomplete"))
        return issues

    try:
        text = path.read_text(encoding='utf-8', errors='replace')
    except Exception as e:
        issues.append(('ERROR', f"Cannot read file: {e}"))
        return issues

    # Word count check
    word_count = len(text.split())
    if level == 'phd' and word_count < MIN_WORDS_PHD:
        issues.append(('WARN', f"Word count ({word_count:,}) below typical PhD threshold ({MIN_WORDS_PHD:,}). "
                                f"May be a chapter or abstract only."))
    elif level == 'masters' and word_count < MIN_WORDS_MASTERS:
        issues.append(('WARN', f"Word count ({word_count:,}) below typical Master's threshold ({MIN_WORDS_MASTERS:,}). "
                                f"May be partial submission."))
    elif level == 'article' and word_count > MAX_WORDS_ARTICLE:
        issues.append(('WARN', f"Word count ({word_count:,}) exceeds typical journal article length ({MAX_WORDS_ARTICLE:,})."))
    else:
        issues.append(('OK', f"Word count: {word_count:,} words"))

    # Section detection
    text_lower = text.lower()
    found_sections = []
    missing_sections = []

    for section, patterns in SECTION_SIGNALS.items():
        if any(re.search(p, text_lower) for p in patterns):
            found_sections.append(section)
        else:
            required = REQUIRED_SECTIONS_THESIS if level in ('phd', 'masters') else REQUIRED_SECTIONS_ARTICLE
            if section in required:
                missing_sections.append(section)

    issues.append(('OK', f"Sections detected: {', '.join(found_sections)}"))
    for sec in missing_sections:
        issues.append(('WARN', f"Required section not detected: '{sec}' — may be embedded or titled differently"))

    # Abstract check
    abstract_match = re.search(r'abstract\s*\n.{50,1000}', text_lower, re.DOTALL)
    if abstract_match:
        abstract_text = abstract_match.group(0)
        abstract_words = len(abstract_text.split())
        if abstract_words < 100:
            issues.append(('WARN', "Abstract appears very short (<100 words)"))
        elif abstract_words > 500:
            issues.append(('WARN', "Abstract appears very long (>500 words) — check word limits"))
        else:
            issues.append(('OK', f"Abstract detected (~{abstract_words} words)"))
    else:
        issues.append(('WARN', "Abstract not clearly detected"))

    # Research question check
    rq_signals = [
        r'research question', r'\bRQ\d', r'aims? to (examine|investigate|explore|analyze)',
        r'objective.{0,20}(is|are)', r'this study (seeks?|intends?)',
    ]
    has_rq = any(re.search(p, text_lower) for p in rq_signals)
    if has_rq:
        issues.append(('OK', "Research question/objective signals detected"))
    else:
        issues.append(('WARN', "Research questions/objectives not clearly detected — verify they are present"))

    # References check
    ref_count = len(re.findall(r'\(([A-Z][a-z]+).*?\d{4}\)', text))
    if ref_count < 10:
        issues.append(('WARN', f"Only {ref_count} citation-format patterns detected — may indicate formatting issues"))
    else:
        issues.append(('OK', f"Approximately {ref_count} citations detected"))

    # Ethics signals
    ethics_signals = [r'ethics', r'IRB', r'institutional review', r'informed consent', r'ethical approval']
    has_ethics = any(re.search(p, text_lower) for p in ethics_signals)
    if not has_ethics:
        issues.append(('WARN', "No ethics/IRB mention detected — flag for Phase 7 review"))
    else:
        issues.append(('OK', "Ethics/IRB mention detected"))

    # Encoding issues
    if ENCODING_ISSUES.search(text):
        issues.append(('WARN', "Encoding artifacts detected — PDF-to-text conversion may have introduced errors"))
    else:
        issues.append(('OK', "No encoding artifacts detected"))

    # Language check (basic)
    non_ascii = sum(1 for c in text if ord(c) > 127)
    non_ascii_pct = non_ascii / len(text) * 100 if text else 0
    if non_ascii_pct > 5:
        issues.append(('WARN', f"High non-ASCII character ratio ({non_ascii_pct:.1f}%) — possible language mixing or PDF extraction issues"))

    return issues


def main():
    parser = argparse.ArgumentParser(description='Academic Research Reviewer — Pre-Submission Check')
    parser.add_argument('--input', required=True, help='Paper text file')
    parser.add_argument('--level', default='phd', choices=['phd', 'masters', 'article', 'proposal'])
    parser.add_argument('--verbose', '-v', action='store_true')
    args = parser.parse_args()

    path = Path(args.input)
    use_color = sys.stdout.isatty()

    COLORS = {'OK': '\033[92m', 'WARN': '\033[93m', 'ERROR': '\033[91m', 'RESET': '\033[0m'} if use_color else {k: '' for k in ['OK','WARN','ERROR','RESET']}
    ICONS = {'OK': '✅', 'WARN': '⚠️ ', 'ERROR': '❌'}

    print(f"\n🎓 Academic Research Reviewer — Pre-Submission Check")
    print(f"{'─' * 55}")
    print(f"File:  {path}")
    print(f"Level: {args.level.upper()}")
    print(f"{'─' * 55}\n")

    issues = check_input(path, args.level)

    has_error = any(lvl == 'ERROR' for lvl, _ in issues)
    has_warn = any(lvl == 'WARN' for lvl, _ in issues)

    for level, msg in issues:
        if level == 'OK' and not args.verbose:
            continue
        color = COLORS.get(level, '')
        reset = COLORS['RESET']
        icon = ICONS.get(level, '  ')
        print(f"  {icon} {color}{level:6s}{reset}  {msg}")

    print(f"\n{'─' * 55}")
    if has_error:
        print("❌ Pre-check FAILED — resolve errors before proceeding")
        sys.exit(1)
    elif has_warn:
        warn_count = sum(1 for lvl, _ in issues if lvl == 'WARN')
        print(f"⚠️  Pre-check PASSED with {warn_count} warning(s)")
        print("   The AI agent will investigate warnings during the review")
    else:
        print("✅ Pre-check PASSED — paper is ready for full review")

    print("   Next: run the full skill workflow or analyze_paper.py\n")
    sys.exit(0)


if __name__ == '__main__':
    main()
