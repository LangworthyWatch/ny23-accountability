#!/usr/bin/env python3
"""check_verdict_labels.py: compare every verdict label that summarizes an entry
against that entry's own frontmatter `verdict:`.

Checks two places:
  1. content/fact-checks/_index.md summary-table rows (last cell = verdict; the
     label is the bold text). An entry with one row must match its frontmatter
     verdict exactly; a per-claim row's label must be stated somewhere in the entry.
  2. Cross-links anywhere in content/ written as
     [title](/fact-checks/slug/) (VERDICT)   or   ... — VERDICT

Usage:  python3 scripts/check_verdict_labels.py [--all]
Exit:   0 = every label matches, 1 = mismatches found.
--all also lists rows whose label is not on the standard verdict list.
"""
import glob, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FC = os.path.join(ROOT, "content", "fact-checks")

LABELS = ["FALSE ATTRIBUTION", "MOSTLY TRUE", "MOSTLY FALSE", "MISSING CONTEXT", "DOCUMENTED PATTERN",
          "NOT SUPPORTED", "NON-RESPONSIVE", "CONTRADICTION", "DEFLECTION", "MISLEADING", "TRUE", "FALSE"]
LABEL_RX = re.compile(r"(?<![A-Z-])(" + "|".join(re.escape(l) for l in LABELS) + r")(?![A-Z-])")


def labels_in(s):
    """Ordered, de-duplicated verdict labels in s (longest match wins)."""
    out = []
    for m in LABEL_RX.finditer(s.upper()):
        if m.group(1) not in out:
            out.append(m.group(1))
    return out


def entries():
    out = {}
    for f in glob.glob(os.path.join(FC, "*.md")):
        if os.path.basename(f).startswith("_"):
            continue
        t = open(f, encoding="utf-8", errors="ignore").read()
        fm = t.split("\n---", 1)[0] if t.startswith("---") else ""
        m = re.search(r'^slug:\s*"?([^"\n]+)"?', fm, re.M)
        slug = m.group(1).strip() if m else os.path.splitext(os.path.basename(f))[0]
        v = re.search(r'^verdict:\s*"?([^"\n]*)"?', fm, re.M)
        draft = bool(re.search(r"^draft:\s*true", fm, re.M))
        out[slug] = {"file": os.path.relpath(f, ROOT), "verdict": (v.group(1).strip() if v else ""), "draft": draft}
    return out


QUALIFIED = re.compile(r"\b(PARTIALLY|ROUGHLY|SUBSTANTIALLY|LARGELY|NARROWLY|SLIGHTLY)\s+[A-Z]", re.I)


def bold_labels(cell):
    """Verdict labels inside **bold** segments of a table cell (the label, not the description).
    A qualified label such as "PARTIALLY TRUE" is off-list, so it yields nothing."""
    out = []
    for seg in re.findall(r"\*\*(.+?)\*\*", cell):
        if QUALIFIED.search(seg):
            return []
        for l in labels_in(seg):
            if l not in out:
                out.append(l)
    return out


def entry_label_set(e):
    """Every verdict label the entry itself states: frontmatter, bold text, Verdict lines, claim headings."""
    body = open(os.path.join(ROOT, e["file"]), encoding="utf-8", errors="ignore").read()
    found = set(labels_in(e["verdict"]))
    for seg in re.findall(r"\*\*(.+?)\*\*", body):
        found |= set(labels_in(seg))
    for line in body.splitlines():
        if re.match(r"\s*(#{2,4} |\*\*Verdict|Verdict)", line) or "| **" in line:
            found |= set(labels_in(line))
    return found


def main():
    show_all = "--all" in sys.argv
    E = entries()
    problems, nonstandard = [], []
    idx = os.path.join(FC, "_index.md")

    rows = {}
    for n, line in enumerate(open(idx, encoding="utf-8"), 1):
        if not line.startswith("|") or "/fact-checks/" not in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.search(r"\]\(/fact-checks/([^/)#]+)", cells[0])
        if m:
            rows.setdefault(m.group(1), []).append((n, cells[-1]))

    for slug, rs in rows.items():
        e = E.get(slug)
        if e is None:
            problems.append(("index", rs[0][0], slug, [], "(no such entry)"))
            continue
        ent_primary = labels_in(e["verdict"])
        ent_all = entry_label_set(e)
        for n, cell in rs:
            if re.match(r"\s*\**\s*Not rated", cell, re.I):
                continue  # claim row the entry deliberately leaves unrated
            got = bold_labels(cell)
            if not got and "**" not in cell:
                # newer rows carry the label as plain text, e.g. "MISSING CONTEXT" or "**FALSE**"
                got = labels_in(re.split(r"[—–]| - ", cell)[0])[:1]
            if not got:
                lead = re.match(r"\s*\*\*(.+?)\*\*", cell)
                nonstandard.append(("index", n, slug, lead.group(1) if lead else cell[:40], e["verdict"]))
                continue
            if len(rs) == 1:
                if not ent_primary or got[0] != ent_primary[0]:
                    problems.append(("index", n, slug, got, e["verdict"]))
            elif any(g not in ent_all for g in got):
                problems.append(("index (claim row)", n, slug, got, "labels in entry: " + ", ".join(sorted(ent_all))))

    xl = re.compile(r"\]\(/fact-checks/([^/)#]+)/?[^)]*\)\s*(?:\(([A-Z][A-Z \-/,]+)\)|[\u2014\u2013-]\s*\*\*([A-Z][A-Z \-]{3,})\*\*)")
    for f in glob.glob(os.path.join(ROOT, "content", "**", "*.md"), recursive=True):
        if f == idx:
            continue
        for n, line in enumerate(open(f, encoding="utf-8", errors="ignore"), 1):
            for m in xl.finditer(line):
                slug, lab = m.group(1), (m.group(2) or m.group(3) or "")
                ls = labels_in(lab)
                if not ls or slug not in E:
                    continue
                ent = labels_in(E[slug]["verdict"])
                if ent and ls[0] != ent[0]:
                    problems.append((os.path.relpath(f, ROOT), n, slug, ls, E[slug]["verdict"]))

    std = set(LABELS)
    for slug, e in sorted(E.items()):
        if not e["draft"] and e["verdict"] and e["verdict"].upper() not in std:
            problems.append((e["file"], 0, slug, [e["verdict"]], "frontmatter verdict is not on the standard list"))

    for where, n, slug, got, want in problems:
        print(f"MISMATCH  {where}:{n}  {slug}\n          label {got}  vs {want or '(none)'}")
    if show_all:
        for where, n, slug, got, want in nonstandard:
            print(f"NONSTANDARD  {where}:{n}  {slug}  label {got!r}  (entry verdict: {want!r})")
    print(f"\ncheck_verdict_labels: {len(problems)} mismatch(es); {len(nonstandard)} row(s) with a non-standard label (--all lists them)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
