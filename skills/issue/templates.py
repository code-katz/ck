#!/usr/bin/env python3
"""templates.py: the steps of `/ck:issue templates`, run from the repository's top folder.

  templates.py          prints every change it would make, and writes nothing
  templates.py write    makes those changes, and prints what it did

The changes: ck's bug, feature or task form (forms/ beside this file) written into .github/ISSUE_TEMPLATE/ for
each kind the repository has no form for; a required Test case input added at the end of an existing bug form's
body when it has none, with nothing else in that form changed; and the labels `to verify` and `verified` made when
missing. Then one `settings:` line for each of the Bug, Feature and Task issue types and the Test Case issue field
the repository lacks, saying what to add and where, since those are set in GitHub's settings, not here.
It never overwrites a file and never commits. Standard library only; a failed gh call prints one line and exits 1.
"""

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
DIR = os.path.join(".github", "ISSUE_TEMPLATE")
KINDS = {"bug": "Bug", "feature": "Feature", "task": "Task"}
WORDS = {"bug": ("bug", "fault", "defect"), "feature": ("feature", "wish", "enhancement", "request", "idea"),
         "task": ("task", "chore")}
LABELS = {"to verify": ("fbca04", "Fixed; waiting for its journey card to be re-run"),
          "verified": ("0e8a16", "Its journey card was re-run and passed")}
TEST_CASE = """- type: input
  id: test_case
  attributes:
    label: Test case
    description: The journey card rows that caught it, as NN-Xn (09-D4), comma-separated, or none.
  validations:
    required: true
"""
FIELD = "Test Case"


class Failed(Exception):
    pass


def gh(*args):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, timeout=20)
    if r.returncode:
        why = (r.stderr.strip().splitlines() or ["no message"])[-1]
        raise Failed(f"gh {' '.join(args[:2])} failed: {why}")
    return r.stdout


def top(text, key):
    """A top-level `key:` value of a form or a template's front matter, without quotes."""
    m = re.search(rf"^{key}:\s*(.*?)\s*$", text, re.M)
    return m.group(1).strip("'\"").strip() if m else ""


def kind(path, text):
    """bug, feature or task, by the form's type:, then its file name and name:; None when it is none of them."""
    t = top(text, "type").lower()
    if t in KINDS:
        return t
    words = (os.path.basename(path) + " " + top(text, "name")).lower()
    return next((k for k, ws in WORDS.items() if any(w in words for w in ws)), None)


def forms():
    """(path, text) for each issue form or template in the repository, config.yml left out."""
    if not os.path.isdir(DIR):
        return []
    out = []
    for f in sorted(os.listdir(DIR)):
        p = os.path.join(DIR, f)
        if os.path.isfile(p) and f.endswith((".yml", ".yaml", ".md")) and f not in ("config.yml", "config.yaml"):
            out.append((p, open(p, encoding="utf-8").read()))
    return out


def has_test_case(text):
    return bool(re.search(r"^\s*(?:id:\s*test_case|label:\s*['\"]?test case['\"]?)\s*$", text, re.M | re.I))


def with_test_case(text):
    """The form with the Test case input added at the end of its body list; None when it has no body list."""
    lines = text.splitlines(keepends=True)
    start = next((n for n, l in enumerate(lines) if re.match(r"body:\s*$", l)), None)
    if start is None:
        return None
    end = next((n for n in range(start + 1, len(lines)) if re.match(r"[^\s#]", lines[n])), len(lines))
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    item = next((re.match(r"(\s*)- ", l) for l in lines[start + 1:end] if re.match(r"\s*- ", l)), None)
    indent = item.group(1) if item else "  "
    if end and not lines[end - 1].endswith("\n"):
        lines[end - 1] += "\n"
    block = "".join(indent + l for l in TEST_CASE.splitlines(keepends=True))
    return "".join(lines[:end]) + block + "".join(lines[end:])


def repo():
    return gh("repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner").strip()


def names(query, key, owner, name):
    """The names GitHub lists for the repository under key, or [] when it lists none or cannot."""
    try:
        data = json.loads(gh("api", "graphql", "-f", f"query={query}", "-f", f"owner={owner}", "-f", f"name={name}"))
        nodes = ((data.get("data") or {}).get("repository") or {}).get(key) or {}
        return [x.get("name") for x in nodes.get("nodes") or [] if x and x.get("name")]
    except (Failed, ValueError):
        return []


Q_TYPES = "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { issueTypes(first: 50) { nodes { name } } } }"
Q_FIELDS = """query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) {
issueFields(first: 50) { nodes { ... on IssueFieldText { id name } } } } }"""


def plan():
    """The changes as (what, path or label, new text or None), then the settings lines."""
    changes, have = [], {}
    for p, text in forms():
        k = kind(p, text)
        if k:
            have.setdefault(k, []).append((p, text))
    for k in KINDS:
        if k not in have:
            p = os.path.join(DIR, f"{k}.yml")
            if os.path.exists(p):
                p = os.path.join(DIR, f"ck-{k}.yml")
            changes.append(("write", p, open(os.path.join(HERE, "forms", f"{k}.yml"), encoding="utf-8").read()))
    notes = []
    for p, text in have.get("bug", []):
        if has_test_case(text):
            continue
        new = with_test_case(text) if p.endswith((".yml", ".yaml")) else None
        if new is None:
            notes.append(f"note: {p} is not a form with a body list, so no Test case input was added to it")
        else:
            changes.append(("add Test case to", p, new))
    labels = {x["name"] for x in json.loads(gh("label", "list", "--limit", "200", "--json", "name") or "[]")}
    changes += [("label", n, None) for n in LABELS if n not in labels]
    owner, name = repo().split("/")
    types = names(Q_TYPES, "issueTypes", owner, name)
    for t in KINDS.values():
        if t not in types:
            notes.append(f"settings: add the {t} issue type, in the organization's Settings, Planning, Issue types")
    if FIELD not in names(Q_FIELDS, "issueFields", owner, name):
        notes.append(f"settings: add a text issue field named {FIELD}, in the organization's Settings, Planning, Issue fields")
    return changes, notes


def main():
    a = sys.argv[1:]
    if a not in ([], ["write"]):
        print("usage: templates.py [write]", file=sys.stderr)
        return 2
    changes, notes = plan()
    for what, target, text in changes:
        if a:
            if what == "write":
                os.makedirs(DIR, exist_ok=True)
                with open(target, "x", encoding="utf-8") as f:
                    f.write(text)
            elif what == "label":
                color, desc = LABELS[target]
                gh("label", "create", target, "--color", color, "--description", desc)
            else:
                with open(target, "w", encoding="utf-8") as f:
                    f.write(text)
        print(f"{what} {target}")
    if not changes:
        print("nothing to change")
    for n in notes:
        print(n)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"templates.py: {e}")
        sys.exit(1)
