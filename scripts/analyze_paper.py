#!/usr/bin/env python3
"""
Academic Research Reviewer — Paper Pre-Processor
Extracts structural elements and computes preliminary metrics from a paper.

Usage:
    python scripts/analyze_paper.py --input paper.txt --output analysis.json
    python scripts/analyze_paper.py --input paper.txt --report
"""

import argparse
import json
import re
import sys
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Optional


# ─── Structural Patterns ─────────────────────────────────────────────────────

SECTION_PATTERNS = {
    'title':            re.compile(r'^#\s+(.+)$|^Title:\s*(.+)$', re.MULTILINE | re.IGNORECASE),
    'abstract':         re.compile(r'(abstract|summary)\s*\n[-─═]+\n|##?\s*(abstract|summary)\b', re.IGNORECASE),
    'introduction':     re.compile(r'##?\s*(introduction|background)\b', re.IGNORECASE),
    'literature_review':re.compile(r'##?\s*(literature review|related work|review of literature|theoretical background)\b', re.IGNORECASE),
    'theoretical_framework': re.compile(r'##?\s*(theoretical framework|conceptual framework|theory)\b', re.IGNORECASE),
    'methodology':      re.compile(r'##?\s*(method(ology)?|research design|materials and methods)\b', re.IGNORECASE),
    'results':          re.compile(r'##?\s*(results?|findings)\b', re.IGNORECASE),
    'discussion':       re.compile(r'##?\s*(discussion)\b', re.IGNORECASE),
    'conclusion':       re.compile(r'##?\s*(conclusion|concluding remarks)\b', re.IGNORECASE),
    'references':       re.compile(r'##?\s*(references?|bibliography|works cited)\b', re.IGNORECASE),
    'limitations':      re.compile(r'##?\s*limitations?\b|limitations?\s+of\s+(this\s+)?study', re.IGNORECASE),
    'appendix':         re.compile(r'##?\s*(appendix|appendices)\b', re.IGNORECASE),
}

RQ_PATTERNS = [
    re.compile(r'research question[s]?\s*[:\-]?\s*(.+?)(?:\n|$)', re.IGNORECASE),
    re.compile(r'RQ\d*\s*[:\-]\s*(.+?)(?:\n|$)', re.IGNORECASE),
    re.compile(r'this study (aims?|seeks?|intends?) to (.+?)(?:\.|$)', re.IGNORECASE),
    re.compile(r'the (purpose|aim|objective) of this (study|research) is to (.+?)(?:\.|$)', re.IGNORECASE),
]

HYPOTHESIS_PATTERNS = [
    re.compile(r'H\d[a-z]?\s*[:\-]\s*(.+?)(?:\n|$)', re.IGNORECASE),
    re.compile(r'hypothesis\s*\d*\s*[:\-]?\s*(.+?)(?:\.|$)', re.IGNORECASE),
    re.compile(r'(it is hypothesized that|we hypothesize that)\s+(.+?)(?:\.|$)', re.IGNORECASE),
]

STATISTICAL_PATTERNS = {
    'p_values':     re.compile(r'p\s*[<=]\s*0?\.\d+', re.IGNORECASE),
    'correlations': re.compile(r'r\s*[=(<]\s*[-]?0?\.\d+', re.IGNORECASE),
    'means':        re.compile(r'M\s*=\s*\d+\.?\d*|mean\s*=\s*\d+\.?\d*', re.IGNORECASE),
    'sds':          re.compile(r'SD\s*=\s*\d+\.?\d*|s\.?d\.?\s*=\s*\d+\.?\d*', re.IGNORECASE),
    'f_stats':      re.compile(r'F\s*\(\s*\d+\s*,\s*\d+\s*\)\s*=\s*\d+\.?\d*', re.IGNORECASE),
    't_stats':      re.compile(r't\s*\(\s*\d+\s*\)\s*=\s*[-]?\d+\.?\d*', re.IGNORECASE),
    'chi_sq':       re.compile(r'[χχ2²]\s*\(\s*\d+\s*\)\s*=\s*\d+\.?\d*', re.IGNORECASE),
    'effect_sizes': re.compile(r"(Cohen'?s?\s*[dDfFg]|η²?|ω²?|r²?|R²?|f²?)\s*=\s*\d+\.?\d*", re.IGNORECASE),
    'alphas':       re.compile(r"(Cronbach'?s?\s*α|alpha)\s*=\s*0?\.\d+", re.IGNORECASE),
    'sem_fit':      re.compile(r'(CFI|TLI|RMSEA|SRMR|GFI|NFI)\s*=\s*0?\.\d+', re.IGNORECASE),
}

CITATION_PATTERN = re.compile(r'\(([A-Z][a-z]+(?:\s+[A-Z][a-z]+)?)(?:\s+et\s+al\.?)?,\s*(\d{4})\)', )
YEAR_PATTERN = re.compile(r'\b(19|20)\d{2}\b')

PROBLEMATIC_PHRASES = {
    'overclaiming': [
        r'this study proves?', r'definitively (shows?|demonstrates?|proves?)',
        r'we (prove|confirm|establish) that', r'(causally?|directly) caused by',
        r'this (study|research) (shows?|demonstrates?) that .{0,50} (always|never|all|every)',
    ],
    'vague_language': [
        r'many researchers?', r'several studies', r'some scholars?',
        r'it is (widely|generally|commonly) (known|accepted|believed|understood)',
        r'research (shows?|suggests?|indicates?) that', r'a lot of', r'kind of', r'sort of',
    ],
    'weak_gap': [
        r'little (is known|research has been done)',
        r'(no|few) (studies?|research) (have|has) examined',
        r'more research is needed',
    ],
    'causal_from_correlation': [
        r'(leads? to|causes?|results? in|impacts?|affects?).{0,30}(correlation|r\s*=)',
    ],
    'inappropriate_register': [
        r"\bdon't\b", r"\bcan't\b", r"\bwon't\b", r"\bhasn't\b", r"\bwouldn't\b",
        r'\ba lot\b', r'\bkind of\b', r'\bsort of\b', r'\bstuff\b',
        r'\bbasically\b', r'\bactually\b', r'\bvery\b.{0,20}\b(important|significant)\b',
    ],
    'p_hacking_signal': [
        r'p\s*=\s*0\.0[34]\d', r'p\s*=\s*0\.04\d', r'marginally significant',
        r'approaching significance', r'trend toward significance',
    ],
}

ETHICS_KEYWORDS = {
    'irb':          re.compile(r'(IRB|ethics committee|institutional review board|ethical approval|ethics approval)', re.IGNORECASE),
    'consent':      re.compile(r'(informed consent|voluntary participation|right to withdraw)', re.IGNORECASE),
    'anonymity':    re.compile(r'(anonymi[sz]|confidential|de-identified)', re.IGNORECASE),
    'data_avail':   re.compile(r'(data availability|data access|data sharing|openly available|supplementary data)', re.IGNORECASE),
    'conflict':     re.compile(r'(conflict of interest|competing interest|no conflict|declaration)', re.IGNORECASE),
    'funding':      re.compile(r'(funding|grant|supported by|financial support)', re.IGNORECASE),
}

METHODOLOGY_SIGNALS = {
    'quantitative': re.compile(r'(survey|questionnaire|experiment|ANOVA|regression|SEM|CFA|t-test|chi-square|correlation|N\s*=\s*\d{2,})', re.IGNORECASE),
    'qualitative':  re.compile(r'(interview|focus group|ethnograph|phenomenolog|grounded theory|thematic analysis|case study|observation|narrative)', re.IGNORECASE),
    'mixed':        re.compile(r'(mixed method|sequential explanatory|concurrent triangulation|QUAL.*QUAN|QUAN.*QUAL)', re.IGNORECASE),
    'systematic_review': re.compile(r'(systematic review|meta.analysis|PRISMA|PROSPERO|forest plot)', re.IGNORECASE),
}


# ─── Analysis Functions ───────────────────────────────────────────────────────

def detect_sections(text: str) -> dict:
    """Detect which sections are present."""
    found = {}
    for section, pattern in SECTION_PATTERNS.items():
        match = pattern.search(text)
        found[section] = {
            'present': bool(match),
            'position': match.start() if match else None
        }
    return found


def count_citations(text: str) -> dict:
    """Analyze citation patterns."""
    citations = CITATION_PATTERN.findall(text)
    years = [int(y) for y in YEAR_PATTERN.findall(text) if 1950 <= int(y) <= 2030]

    if not years:
        return {'total_citation_instances': 0, 'unique_citations': 0, 'year_range': None,
                'median_year': None, 'recent_citations_pct': 0, 'most_cited': [],
                'possible_over_reliance': []}

    recent = [y for y in years if y >= 2019]
    citation_freq = {}
    for author, year in citations:
        key = f"{author} ({year})"
        citation_freq[key] = citation_freq.get(key, 0) + 1

    most_cited = sorted(citation_freq.items(), key=lambda x: x[1], reverse=True)[:5]

    return {
        'total_citation_instances': len(citations),
        'unique_citations': len(set(f"{a} {y}" for a, y in citations)),
        'year_range': [min(years), max(years)] if years else None,
        'median_year': sorted(years)[len(years)//2] if years else None,
        'recent_citations_pct': round(100 * len(recent) / len(years)) if years else 0,
        'most_cited': [{'citation': c, 'count': n} for c, n in most_cited],
        'possible_over_reliance': [c for c, n in citation_freq.items() if n > 5],
    }


def detect_rqs_and_hypotheses(text: str) -> dict:
    """Find research questions and hypotheses."""
    rqs, hypotheses = [], []
    for pattern in RQ_PATTERNS:
        for match in pattern.finditer(text):
            groups = [g for g in match.groups() if g]
            if groups:
                rq = groups[-1].strip()[:200]
                if len(rq) > 20 and rq not in rqs:
                    rqs.append(rq)
    for pattern in HYPOTHESIS_PATTERNS:
        for match in pattern.finditer(text):
            groups = [g for g in match.groups() if g]
            if groups:
                h = groups[-1].strip()[:200]
                if len(h) > 20 and h not in hypotheses:
                    hypotheses.append(h)
    return {
        'research_questions': rqs[:8],
        'rq_count': len(rqs),
        'hypotheses': hypotheses[:10],
        'hypothesis_count': len(hypotheses),
    }


def detect_methodology(text: str) -> dict:
    """Detect methodology type."""
    scores = {}
    for mtype, pattern in METHODOLOGY_SIGNALS.items():
        matches = pattern.findall(text)
        scores[mtype] = len(matches)
    total = sum(scores.values()) or 1
    dominant = max(scores, key=scores.get) if any(scores.values()) else 'unclear'
    return {
        'dominant_type': dominant,
        'signal_counts': scores,
        'confidence': round(100 * scores.get(dominant, 0) / total),
    }


def detect_statistics(text: str) -> dict:
    """Find and analyze statistical elements."""
    found = {}
    for stat_type, pattern in STATISTICAL_PATTERNS.items():
        matches = pattern.findall(text)
        found[stat_type] = len(matches)

    # Check for effect size reporting
    has_stats = found.get('p_values', 0) > 0 or found.get('f_stats', 0) > 0
    has_effect = found.get('effect_sizes', 0) > 0
    has_reliability = found.get('alphas', 0) > 0

    # P-value clustering check (p-hacking signal)
    p_vals = re.findall(r'p\s*[<=]\s*(0?\.\d+)', text, re.IGNORECASE)
    p_near_threshold = sum(1 for p in p_vals
                          if 0.030 <= float(p.lstrip('0') or '0') <= 0.049)
    p_hacking_signal = (len(p_vals) > 3 and
                        p_near_threshold / len(p_vals) > 0.5) if p_vals else False

    return {
        'stat_elements': found,
        'has_statistical_tests': has_stats,
        'reports_effect_sizes': has_effect,
        'reports_reliability': has_reliability,
        'p_value_count': len(p_vals),
        'p_values_near_threshold': p_near_threshold,
        'p_hacking_signal': p_hacking_signal,
    }


def detect_problematic_language(text: str) -> dict:
    """Flag problematic language patterns."""
    flagged = {}
    for category, patterns in PROBLEMATIC_PHRASES.items():
        matches = []
        for pat in patterns:
            for m in re.finditer(pat, text, re.IGNORECASE):
                snippet = text[max(0, m.start()-30):m.end()+30].replace('\n', ' ')
                matches.append({'text': snippet.strip(), 'position': m.start()})
        if matches:
            flagged[category] = matches[:5]  # cap at 5 per category
    return flagged


def detect_ethics(text: str) -> dict:
    """Check ethics-related mentions."""
    found = {}
    for keyword, pattern in ETHICS_KEYWORDS.items():
        found[keyword] = bool(pattern.search(text))
    return found


def compute_readability_metrics(text: str) -> dict:
    """Basic readability metrics."""
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
    words = text.split()
    if not sentences:
        return {}

    avg_sentence_len = len(words) / len(sentences)
    long_sentences = sum(1 for s in sentences if len(s.split()) > 50)
    word_count = len(words)
    char_count = len(text)

    # Passive voice approximation
    passive_count = len(re.findall(r'\b(is|are|was|were|be|been|being)\s+\w+ed\b', text, re.IGNORECASE))

    return {
        'word_count': word_count,
        'sentence_count': len(sentences),
        'avg_sentence_length': round(avg_sentence_len, 1),
        'long_sentences_50plus_words': long_sentences,
        'passive_voice_instances': passive_count,
        'estimated_pages': round(word_count / 250),
    }


def run_full_analysis(text: str, filename: str = '') -> dict:
    """Run complete pre-processing analysis."""
    print("🔬 Running structural analysis...")
    sections = detect_sections(text)
    sections_present = [k for k, v in sections.items() if v['present']]
    sections_missing = [k for k, v in sections.items()
                       if not v['present'] and k not in ('appendix', 'limitations')]

    print("📚 Analyzing citations...")
    citations = count_citations(text)

    print("❓ Detecting research questions...")
    rqs = detect_rqs_and_hypotheses(text)

    print("🔭 Detecting methodology type...")
    methodology = detect_methodology(text)

    print("📊 Analyzing statistical content...")
    statistics = detect_statistics(text)

    print("⚠️  Scanning for problematic language...")
    problematic = detect_problematic_language(text)

    print("⚖️  Checking ethics mentions...")
    ethics = detect_ethics(text)

    print("📏 Computing readability metrics...")
    readability = compute_readability_metrics(text)

    # Pre-screening flags
    flags = []
    if sections_missing:
        for s in sections_missing:
            severity = 'CRITICAL' if s in ('methodology', 'results', 'abstract') else 'MAJOR'
            flags.append({'severity': severity, 'type': 'missing_section',
                         'description': f"Section '{s}' not detected"})

    if citations['recent_citations_pct'] < 30 and citations['total_citation_instances'] > 10:
        flags.append({'severity': 'MAJOR', 'type': 'citation_currency',
                     'description': f"Only {citations['recent_citations_pct']}% of citations are from 2019 or later"})

    if statistics['p_hacking_signal']:
        flags.append({'severity': 'MAJOR', 'type': 'p_hacking_signal',
                     'description': "Unusual clustering of p-values near 0.05 threshold"})

    if statistics['has_statistical_tests'] and not statistics['reports_effect_sizes']:
        flags.append({'severity': 'MAJOR', 'type': 'missing_effect_sizes',
                     'description': "Statistical tests reported but no effect sizes found"})

    if not ethics['irb']:
        flags.append({'severity': 'CRITICAL', 'type': 'ethics',
                     'description': "No IRB/ethics approval mention detected — verify if human subjects involved"})

    if 'overclaiming' in problematic:
        flags.append({'severity': 'MAJOR', 'type': 'language',
                     'description': f"Overclaiming language detected in {len(problematic['overclaiming'])} location(s)"})

    if rqs['rq_count'] == 0:
        flags.append({'severity': 'CRITICAL', 'type': 'rq',
                     'description': "No research questions detected — may be embedded in text"})

    return {
        'file': filename,
        'sections': {'present': sections_present, 'missing': sections_missing},
        'citations': citations,
        'research_questions': rqs,
        'methodology': methodology,
        'statistics': statistics,
        'problematic_language': problematic,
        'ethics': ethics,
        'readability': readability,
        'pre_screening_flags': flags,
        'flag_counts': {
            'critical': sum(1 for f in flags if f['severity'] == 'CRITICAL'),
            'major': sum(1 for f in flags if f['severity'] == 'MAJOR'),
            'total': len(flags)
        }
    }


def print_report(analysis: dict):
    """Print human-readable analysis report."""
    print("\n" + "═" * 60)
    print("  ACADEMIC RESEARCH PRE-SCREENING REPORT")
    print("═" * 60)
    print(f"\n📄 File: {analysis['file']}")

    r = analysis['readability']
    print(f"📏 Length: {r.get('word_count', '?')} words (~{r.get('estimated_pages', '?')} pages)")
    print(f"📐 Avg sentence length: {r.get('avg_sentence_length', '?')} words")

    # Sections
    present = analysis['sections']['present']
    missing = analysis['sections']['missing']
    print(f"\n📋 Sections: {len(present)} detected, {len(missing)} missing")
    if missing:
        print(f"   ⚠️  Missing: {', '.join(missing)}")

    # Methodology
    m = analysis['methodology']
    print(f"\n🔭 Methodology: {m['dominant_type'].replace('_', ' ').title()} ({m['confidence']}% confidence)")

    # Research questions
    rq = analysis['research_questions']
    print(f"\n❓ Research Questions detected: {rq['rq_count']}")
    for i, q in enumerate(rq['research_questions'][:3], 1):
        print(f"   RQ{i}: {q[:100]}...")

    # Citations
    c = analysis['citations']
    print(f"\n📚 Citations: {c['total_citation_instances']} instances, {c['unique_citations']} unique")
    if c['year_range']:
        print(f"   Year range: {c['year_range'][0]}–{c['year_range'][1]}")
        print(f"   Recent (2019+): {c['recent_citations_pct']}%")
    if c['possible_over_reliance']:
        print(f"   ⚠️  Possible over-reliance: {', '.join(c['possible_over_reliance'][:3])}")

    # Statistics
    s = analysis['statistics']
    if s['has_statistical_tests']:
        print(f"\n📊 Statistical content:")
        print(f"   p-values: {s['p_value_count']}")
        print(f"   Effect sizes: {'✅' if s['reports_effect_sizes'] else '❌ NOT FOUND'}")
        print(f"   Reliability (α): {'✅' if s['reports_reliability'] else '—'}")
        if s['p_hacking_signal']:
            print(f"   ⚠️  P-hacking signal detected!")

    # Ethics
    e = analysis['ethics']
    print(f"\n⚖️  Ethics: IRB={'✅' if e['irb'] else '❌'} | Consent={'✅' if e['consent'] else '—'} | Funding={'✅' if e['funding'] else '—'}")

    # Flags
    flags = analysis['pre_screening_flags']
    if flags:
        print(f"\n🚩 Pre-Screening Flags: {analysis['flag_counts']['critical']} CRITICAL, {analysis['flag_counts']['major']} MAJOR")
        for flag in flags:
            icon = '🔴' if flag['severity'] == 'CRITICAL' else '🟠'
            print(f"   {icon} {flag['description']}")
    else:
        print("\n✅ No automatic flags raised")

    print("\n" + "═" * 60)
    print("Feed analysis.json to the AI agent for full review.")
    print("═" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description='Academic Research Pre-Processor')
    parser.add_argument('--input', required=True, help='Input paper text file')
    parser.add_argument('--output', default='analysis.json', help='Output JSON file')
    parser.add_argument('--report', action='store_true', help='Print human-readable report')
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        print(f"❌ File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    text = path.read_text(encoding='utf-8', errors='replace')
    print(f"📖 Read {len(text):,} characters from {path.name}")

    analysis = run_full_analysis(text, filename=str(path))

    Path(args.output).write_text(json.dumps(analysis, indent=2, ensure_ascii=False))
    print(f"💾 Analysis saved to {args.output}")

    if args.report:
        print_report(analysis)


if __name__ == '__main__':
    main()
