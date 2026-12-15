"""Two navigators, only one of whom knows the destination.

The setup pits machine precision against maternal endurance: the
GPS promised an 18-minute trip, then Mom's call stretched to 41
minutes, quietly more than doubling the journey. The punchline
notices the asymmetry -- just one voice actually knew where the
driver was headed, yet both felt qualified to issue directions.
Everyone who has taken a parent's call behind the wheel recognizes
that second, purely confident navigation system.
"""

import os
import sys

ENTRY = (
    "GPS said 18 minutes, Mom called for 41 — only one knew "
    "where I was going, but both gave directions."
)
LIMIT = 200


def inspect(text):
    findings = []
    if not text.strip():
        findings.append("nothing to submit")
    if any(ch in text for ch in "\n\r\t"):
        findings.append("line breaks and tabs are not allowed")
    if text.strip() != text:
        findings.append("remove leading or trailing spaces")
    if len(text) > LIMIT:
        findings.append(f"over budget by {len(text) - LIMIT} characters")
    if text.count("  "):
        findings.append("collapse repeated spaces")
    return findings


def main():
    findings = inspect(ENTRY)
    if findings:
        for finding in findings:
            print(f"problem: {finding}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(ENTRY)
    print(ENTRY)
    print(f"[{len(ENTRY)}/{LIMIT}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
