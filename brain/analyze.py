from typing import Literal
import ollama
from pydantic import BaseModel


class Report(BaseModel):
    severity: Literal["low", "medium", "high", "critical"]
    service: str
    likely_cause: str
    evidence: list[str]
    suggested_fix: str


with open("brain/sample.log", encoding="utf-8") as f:
    logs = f.read()

prompt = f"""You are a senior SRE. Read these server logs and find the root cause.

Rules:
- Look at what changed just before the first error (deploys, restarts, config changes).
- severity must be one of: low, medium, high, critical.
- evidence must be exact log lines that support your answer.
- Be specific. Do not give generic advice.

Logs:
{logs}
"""

res = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": prompt}],
    format=Report.model_json_schema(),
)

report = Report.model_validate_json(res["message"]["content"])
print(report.model_dump_json(indent=2))