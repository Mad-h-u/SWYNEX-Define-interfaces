# Virtual Sensor Interface Specification (v1.0)

Input: UTF-8 CSV with a header row, fields in this order. All fields are required.

| Field | Type | Unit | Allowed (assumption unless noted) |
|---|---|---|---|
| sample_id | text | none | `SAMPLE-` + 4 digits, unique |
| timestamp | text | UTC, ISO 8601 (dictionary: ISO date/time) | `YYYY-MM-DDTHH:MM:SSZ` |
| sensor | text | none | voltage, current, temperature |
| value | number | voltage: V, current: A, temperature: °C (assumed) | 0 to 100 inclusive |
| threshold | number | same as value | 0 to 100 inclusive |
| status | text | none | open, pending, closed |

The data dictionary does not define units or ranges for value and threshold. Those above are my assumptions.

## Errors
Missing, badly formatted or out-of-range data is reported per record. An empty file, wrong header or header-only file is reported for the whole file. Nothing is corrected or filled in.

## Output (JSON)
`valid`, `file_errors`, and per record `sample_id` and `errors`. Error-free records also get `unit` and `above_threshold` (value > threshold; equal is not above). Being above the threshold is not a validation error. `status` is checked but not changed.

## Example
Input: `SAMPLE-0003,2026-01-01T10:00:00Z,temperature,71,56,pending`

Output record: `{"sample_id": "SAMPLE-0003", "errors": [], "unit": "degC", "above_threshold": true}`
