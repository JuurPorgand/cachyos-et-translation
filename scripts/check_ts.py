#!/usr/bin/env python3
"""Validate Qt Linguist .ts files and report translation coverage.

Usage: check_ts.py FILE.ts [FILE.ts ...]

Checks XML well-formedness, counts finished/unfinished messages, and flags
placeholder mismatches (%1, %2, %n) between source and translation.
Exits non-zero on malformed XML or placeholder mismatches.
"""

import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

PLACEHOLDER = re.compile(r"%n|%\d+")


def placeholders(text):
    return Counter(PLACEHOLDER.findall(text or ""))


def check(path):
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        print(f"{path}: MALFORMED XML: {exc}")
        return False

    total = finished = 0
    problems = []
    for context in root.findall("context"):
        name = context.findtext("name", "?")
        for message in context.findall("message"):
            if message.find("translation") is not None and \
                    message.find("translation").get("type") == "vanished":
                continue
            total += 1
            source = message.findtext("source", "")
            translation = message.find("translation")
            if translation is None or translation.get("type") == "unfinished":
                continue
            forms = [f.text for f in translation.findall("numerusform")]
            texts = forms if forms else [translation.text]
            if not any(t and t.strip() for t in texts):
                continue
            finished += 1
            for text in texts:
                if not text:
                    continue
                want, got = placeholders(source), placeholders(text)
                # A plural form may legitimately drop %n (e.g. singular
                # "one app"); other placeholders must match exactly.
                if forms:
                    want.pop("%n", None)
                    got.pop("%n", None)
                if got != want:
                    problems.append(
                        f"  [{name}] placeholder mismatch: {source!r} -> {text!r}"
                    )

    pct = (100 * finished // total) if total else 0
    print(f"{path}: {finished}/{total} finished ({pct}%), "
          f"{total - finished} unfinished, language={root.get('language')}")
    for problem in problems:
        print(problem)
    return not problems


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    ok = all(check(path) for path in argv[1:])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
