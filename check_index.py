#!/usr/bin/env python3
"""Check that every repository this index points at actually exists.

The index makes one promise: each row names a repository that holds the work. That is a
claim about the world, so it is checked against github.com instead of trusted.

    python3 check_index.py
"""

import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

LINK = re.compile(r"https://github\.com/(YoussefAxiom/[A-Za-z0-9._-]+)")
COURSES = ["kaggle-python", "kaggle-intro-machine-learning", "kaggle-intermediate-machine-learning"]


def linked_repositories(*paths):
    found = set()
    for path in paths:
        found.update(LINK.findall(Path(path).read_text(encoding="utf-8")))
    return sorted(found)


def reachable(slug, timeout=20):
    request = urllib.request.Request(f"https://github.com/{slug}", method="HEAD",
                                     headers={"User-Agent": "kaggle-learn-index-check"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status == 200
    except urllib.error.HTTPError as error:
        return error.code == 200
    except Exception:
        return False


def main():
    repositories = linked_repositories("README.md", "STATUS.md")
    if not repositories:
        print("no repository links found, which cannot be right")
        return 1

    problems = []
    for slug in repositories:
        ok = reachable(slug)
        print(f"{'ok  ' if ok else 'MISS'} {slug}")
        if not ok:
            problems.append(slug)

    names = {slug.split("/")[1] for slug in repositories}
    for course in COURSES:
        if course not in names:
            problems.append(f"course row missing: {course}")
            print(f"MISS course row: {course}")

    if problems:
        print(f"\n{len(problems)} problem(s): {', '.join(problems)}")
        return 1
    print(f"\nall {len(repositories)} linked repositories resolve, and every course row is present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
