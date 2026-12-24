# SWYNEX Task 1: Define interfaces (simulated sensor monitor)

Interface specification: [INTERFACE_SPEC.md](INTERFACE_SPEC.md). All data is fictional/synthetic.

## Setup and run
Python 3.8 or later, standard library only. From this folder:

    python tests/run_tests.py
    python src/validate.py input/practice-data.csv

## Workflow
`input/practice-data.csv` → `src/validate.py` (rules from the spec) → `output/validation-report.json`.
Test results: `output/validation-template.csv` (the filled validation template). Log: `evidence/test-log.txt`.
Test inputs in `tests/data/` are synthetic. The originals in `input/` are not modified.

## Decisions
- Reject and report bad data instead of repairing it.
- Keep the alarm condition (`above_threshold`) separate from validity and `status`.
- CSV is the defined interface; `mock-input.json` is included for reference and is not read by the script.

## Assumptions
Units (V, A, °C), the 0–100 range, the ID format, and the sensor and status lists are inferred from the practice data or chosen by me.

## Limitations
No real hardware, live streaming or timing checks. Timestamp order and gaps are not checked. One range is used for all sensors. Only 24 practice records.

## Tools
Python. AI assistance (Claude) was used to draft the spec, code and documents.
