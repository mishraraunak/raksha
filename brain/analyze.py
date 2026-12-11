import sys
from typing import Literal

import ollama
from pydantic import BaseModel

from evidence import read_lines, find_errors, change_before

MODEL = "qwen2.5:7b"


class Report(BaseModel):
    severity: Literal["low", "medium", "high", "critical"]
    service: str
    likely_cause: str
    evidence: list[str]
    suggested_fix: str


path = sys.argv[1] if len(sys.argv) > 1 else "brain/sample.log"
lines = read_lines(path)
errors = find_errors(lines)

if not errors:
    print("no errors found")
    sys.exit(0)

first = errors[0]
change = change_before(lines, first)
logs = "\n".join(lines)

facts = f"""Total error lines: {len(errors)}
First error: {lines[first]}
Last change before the first error: {change or "none found"}"""

prompt = f"""You are a senior SRE. Find the root cause of this incident.

Facts found by code (these are true):
{facts}

Full logs:
{logs}

Rules:
- If a change happened just before the first error, treat it as the most likely cause.
- Only use what is in the facts and logs. Do not invent versions, migrations or anything not shown.
- evidence must be exact log lines.
"""

res = ollama.chat(
    model=MODEL,
    messages=[{"role": "user", "content": prompt}],
    format=Report.model_json_schema(),
)

report = Report.model_validate_json(res["message"]["content"])
print(report.model_dump_json(indent=2))