"""Run from the repository root: python tests/run_tests.py"""
import csv, hashlib, json, sys
sys.path.insert(0, "src")
from validate import validate

def digest(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()

def summary(r):
    errs = r["file_errors"] + [e for x in r["records"] for e in x["errors"]]
    return f"valid={r['valid']}; records={len(r['records'])}; errors={errs}"

D = "tests/data/synthetic_"
cases = [
 ("T01", "Normal input", "input/practice-data.csv", "valid=True; records=24; errors=[]"),
 ("T02", "Empty input", D+"empty.csv", "valid=False; records=0; errors=['empty file or wrong header']"),
 ("T02b", "Missing value", D+"missing_value.csv", "valid=False; records=1; errors=['value: missing']"),
 ("T03", "Constraint violation", D+"out_of_range.csv", "valid=False; records=1; errors=['value: outside 0-100']"),
]
rows, log = [], []
for tid, name, path, expected in cases:
    before = digest(path)
    report = validate(path)
    observed = summary(report)
    ok = observed == expected and digest(path) == before
    rows.append([tid, name, expected, observed, "PASS" if ok else "FAIL", "evidence/test-log.txt"])
    log.append(f"{tid} {name} | {path}\n  expected: {expected}\n  observed: {observed}\n  input unchanged: {digest(path) == before}\n  {'PASS' if ok else 'FAIL'}")
    if tid == "T01":
        with open("output/validation-report.json", "w") as fh:
            json.dump(report, fh, indent=2)
with open("output/validation-template.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["test_id","test_case","expected","observed","pass_fail","evidence"])
    w.writerows(rows)
text = f"Python {sys.version.split()[0]}\n" + "\n".join(log) + "\n"
open("evidence/test-log.txt", "w").write(text)
print(text)
sys.exit(any(r[4] == "FAIL" for r in rows))
