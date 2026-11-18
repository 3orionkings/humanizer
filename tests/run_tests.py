#!/usr/bin/env python3
"""Run the linter's test cases against scripts/lint.py.

    python3 -I -B tests/run_tests.py

lint_cases.json holds sentences that must and must not be flagged; vocab_catalogue.json holds every
word the research catalogue names, each of which must be flagged. Both files are exported from
github.com/3orionkings/writing-skills. Exit status 0 when every case passes, 1 otherwise.
Standard library only.
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LINT = os.path.join(os.path.dirname(HERE), "scripts", "lint.py")


def run(args, stdin=None):
    p = subprocess.run([sys.executable, "-I", "-B", LINT] + args, input=stdin, capture_output=True, text=True, cwd=HERE)
    return p.returncode, p.stdout


def matches(f, want):
    for k, v in want.items():
        if k in ("category", "severity"):
            if f.get(k) != v:
                return False
        elif v.lower() not in str(f.get(k, "")).lower():
            return False
    return True


def main():
    failed, total = [], 0
    for c in json.load(open(os.path.join(HERE, "lint_cases.json"), encoding="utf-8")):
        total += 1
        if "argv_only" in c:
            code, out = run(c["argv_only"])
            data = None
        else:
            code, out = run(["-", "--json"] + c.get("args", []), stdin=c["text"])
            try:
                data = json.loads(out)
            except ValueError:
                data = None
        problems = []
        for e in c["expect"]:
            if "exit" in e:
                if code != e["exit"]:
                    problems.append("exit %d, wanted %d" % (code, e["exit"]))
            elif "stdout" in e:
                if e["stdout"] not in out:
                    problems.append("output lacks %r" % e["stdout"])
            elif data is None:
                problems.append("no JSON report")
                break
            elif "hard" in e:
                if data["hard"] != e["hard"]:
                    problems.append("%d hard findings, wanted %d" % (data["hard"], e["hard"]))
            elif "has" in e:
                if not any(matches(f, e["has"]) for f in data["findings"]):
                    problems.append("no finding %s" % json.dumps(e["has"]))
            elif "lacks" in e:
                hit = [f for f in data["findings"] if matches(f, e["lacks"])]
                if hit:
                    problems.append("unwanted %s/%s: %s" % (hit[0]["category"], hit[0]["severity"], hit[0]["note"]))
        print("  %-5s %s%s" % ("ok" if not problems else "FAIL", c["id"], "" if not problems else "  " + "; ".join(problems)))
        if problems:
            failed.append(c["id"])

    cat = json.load(open(os.path.join(HERE, "vocab_catalogue.json"), encoding="utf-8"))
    missed = []
    for w in cat["words"]:
        _, out = run(["-", "--json"], stdin=cat["template"].format(w=w))
        if not any(f["category"] in ("vocabulary", "filler", "phrase") for f in json.loads(out)["findings"]):
            missed.append(w)
    total += 1
    print("  %-5s vocabulary catalogue (%d words)%s" % ("ok" if not missed else "FAIL", len(cat["words"]),
                                                      "" if not missed else "  missed: " + ", ".join(missed)))
    if missed:
        failed.append("vocabulary catalogue")
    print("\nhumanizer tests: %d of %d passed" % (total - len(failed), total))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
