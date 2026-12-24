"""Check sensor CSV data against INTERFACE_SPEC.md. Never modifies the input."""
import csv, json, math, re, sys
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "degC"}
STATUSES = {"open", "pending", "closed"}

def check_row(row, seen):
    errors = []
    if None in row:
        errors.append("too many columns")
    for f in FIELDS:
        if not (row.get(f) or "").strip():
            errors.append(f"{f}: missing")
    if errors:
        return errors
    sid = row["sample_id"]
    if not re.fullmatch(r"SAMPLE-[0-9]{4}", sid):
        errors.append("sample_id: bad format")
    elif sid in seen:
        errors.append("sample_id: duplicate")
    seen.add(sid)
    try:
        datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append("timestamp: not YYYY-MM-DDTHH:MM:SSZ")
    if row["sensor"] not in UNITS:
        errors.append("sensor: unknown")
    for f in ("value", "threshold"):
        try:
            n = float(row[f])
        except ValueError:
            errors.append(f"{f}: not a number")
            continue
        if not math.isfinite(n) or not 0 <= n <= 100:
            errors.append(f"{f}: outside 0-100")
    if row["status"] not in STATUSES:
        errors.append("status: unknown")
    return errors

def validate(path):
    report = {"file": path, "valid": False, "file_errors": [], "records": []}
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != FIELDS:
            report["file_errors"].append("empty file or wrong header")
            return report
        seen = set()
        for row in reader:
            errors = check_row(row, seen)
            rec = {"sample_id": row.get("sample_id"), "errors": errors}
            if not errors:
                rec["unit"] = UNITS[row["sensor"]]
                rec["above_threshold"] = float(row["value"]) > float(row["threshold"])
            report["records"].append(rec)
    if not report["records"]:
        report["file_errors"].append("no data records")
    report["valid"] = not report["file_errors"] and not any(r["errors"] for r in report["records"])
    return report

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python src/validate.py <input.csv>")
    result = validate(sys.argv[1])
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["valid"] else 1)
