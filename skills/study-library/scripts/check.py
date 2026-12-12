"""Read-only checks for two library Markdown files. Requires Python 3.9+."""
import argparse
from collections import Counter
from pathlib import Path
import re
from urllib.parse import unquote


def rows(text, heading, columns):
    """Compare the standard data columns, leaving the link column to link checks."""
    active = False
    result = Counter()
    for line in text.splitlines():
        h = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
        if h:
            active = h[1].casefold() == heading.casefold()
        elif active and line.startswith("|"):
            fields = [re.sub(r"</?span\b[^>]*>", "", s.strip())
                      for s in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            if fields[0] in ("Term", "Figure") or re.fullmatch(r"[-:\s]+", fields[0]):
                continue
            result[tuple(fields[:columns])] += 1
    return result


def links(text):
    return {unquote(url) for url in re.findall(r"\]\(([^)\s]+)\)", text)
            if not url.startswith("#")}


def check(a, b):
    issues = []
    for label in ("Key numbers", "Key terms"):
        before, after = (rows(t, label, 4) for t in (a, b))
        for row in before - after:
            issues.append(f"Review {label} row: {' | '.join(row)}")
    todo = r"(?m)^[-*] \[[ xX]\] (.+)$"
    lost = Counter(re.findall(todo, a)) - Counter(re.findall(todo, b))
    issues.extend(f"Review checklist item: {item}" for item in lost)
    for token in ("[V]", "[V-sec]", "[E]"):
        if token in a and token not in b:
            issues.append(f"Missing evidence type: {token}")
    for link in set(re.findall(r"\]\((#[^)\s]+)\)", a)):
        if link not in b:
            issues.append(f"Review retired section link: {link}")
    for marker in set(re.findall(r"(?m)^##\s+(.+?)\s*$", a)):
        if not re.search(r"(?m)^#{1,6}\s+" + re.escape(marker) + r"\s*$", b):
            issues.append(f"Review retired heading and incoming links: {marker}")
    old_answers = len(re.findall(r"<details\b", a, re.I))
    if b.lower().count("<summary>") < old_answers:
        issues.append("Fewer expandable items than in the source")
    for el in ("details", "summary"):
        if len(re.findall(fr"<{el}\b", b, re.I)) != b.lower().count(f"</{el}>"):
            issues.append(f"Unbalanced {el} elements")
    new_links = links(b)
    for link in sorted(links(a)):
        if link not in new_links:
            issues.append(f"Review source link: {link}")
    if len(re.findall(r"^# ", b, re.M)) != 1:
        issues.append("Expected one top-level heading")
    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revision", type=Path)
    args = parser.parse_args()
    issues = check(*(file.read_text(encoding="utf-8-sig")
                     for file in (args.original, args.revision)))
    for issue in issues:
        print(issue)
    if not issues:
        print("Structural checks passed. Review meaning, examples and link targets separately.")
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
