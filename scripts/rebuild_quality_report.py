#!/usr/bin/env python3
"""Build a lightweight quality report for encyclopedia completeness.

Output: pages/quality-report.md

Counts common placeholders and lists top occurrences.
No web access.
"""

from __future__ import annotations

import os
import re
import sys

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(BASE, "pages", "quality-report.md")

TARGET_DIRS = [
    os.path.join(BASE, "pages"),
]

# Exclude auto-generated reports + meta/backlog docs that intentionally contain placeholders.
EXCLUDE_BASENAMES = {
    "content-gaps.md",
    "quality-report.md",
    "daily-report.md",
    "link-health.md",
    "namu-backlog.md",
    "encyclopedia-roadmap.md",
    "system_status.md",
    "verification-queue.md",
    "preflight-report.md",
    "self-heal-report.md",
    "watchdog-report.md",
    "source-confidence.md",
    "facts-index.md",
    "fact-conflicts.md",
    "official-platform-watch.md",
    "awards-official-watch.md",
    "brand-evidence-watch.md",
    "future-watch.md",
    "future-candidates.md",
}
EXCLUDE_DIR_PARTS = {
    os.path.join("pages", "checklists"),
    os.path.join("pages", "recommendations"),
    os.path.join("pages", "templates"),
}

PATTERNS = [
    ("교차검증 필요", re.compile(r"교차검증\s*필요")),
    ("참고(2차)", re.compile(r"참고\s*\(?2차\)?")),
    ("요약 보강 필요", re.compile(r"요약\s*보강\s*필요")),
    ("(페이지 내 표기 확인 필요)", re.compile(r"페이지\s*내\s*표기\s*확인\s*필요")),
    ("(확인 필요)", re.compile(r"\(?확인\s*필요\)?")),
    ("검증불가", re.compile(r"검증\s*불가")),
    ("추가 필요", re.compile(r"추가\s*필요")),
    ("미확정", re.compile(r"미확정")),
]


def iter_md_files():
    for d in TARGET_DIRS:
        for root, _, files in os.walk(d):
            rp = os.path.relpath(root, BASE)
            if any(rp.startswith(p) for p in EXCLUDE_DIR_PARTS):
                continue
            for fn in files:
                if fn.endswith(".md") and fn not in EXCLUDE_BASENAMES:
                    yield os.path.join(root, fn)


def rel(p: str) -> str:
    return os.path.relpath(p, BASE)


def is_policy_or_legend_line(line: str) -> bool:
    stripped = line.strip()
    if " | " in stripped and ("공식확정" in stripped or "보도(1차)" in stripped):
        return True
    if stripped.startswith(">") and "상태:" in stripped:
        return True
    if "애매한 건" in stripped:
        return True
    return False


def main() -> int:
    counts = {label: 0 for label, _ in PATTERNS}
    hits = {label: [] for label, _ in PATTERNS}

    for path in iter_md_files():
        txt = open(path, encoding="utf-8").read().splitlines()
        for i, ln in enumerate(txt, start=1):
            if is_policy_or_legend_line(ln):
                continue
            for label, pattern in PATTERNS:
                if pattern.search(ln):
                    counts[label] += 1
                    if len(hits[label]) < 15:
                        hits[label].append(f"- {rel(path)}:{i} · {ln.strip()[:140].rstrip()}")

    out = [
        "# 품질 리포트(자동)",
        "",
        "> 목적: ‘백과사전형’ 완성도를 방해하는 placeholder/미검증 항목을 빠르게 파악합니다.",
        "> 메모: 이 페이지는 자동 생성됩니다.",
        "",
        "---",
        "",
        "## 카운트",
    ]

    for label in counts:
        out.append(f"- `{label}`: **{counts[label]}**")

    out.append("")
    out.append("---")
    out.append("")

    for label, _ in PATTERNS:
        out.append(f"## {label} (상위 {len(hits[label])}개 위치)")
        if hits[label]:
            out.extend(hits[label])
        else:
            out.append("- (없음)")
        out.append("")

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    print("rebuild_quality_report: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
