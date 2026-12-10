"""Turn the pytest JUnit report into GitHub annotations + a job summary (visible on the Actions run page)."""
import os
import sys
import xml.etree.ElementTree as ET

path = sys.argv[1] if len(sys.argv) > 1 else "reports/junit.xml"
if not os.path.exists(path):
    print("::error::No test report found - the tests did not run")
    sys.exit(0)
cases = list(ET.parse(path).iter("testcase"))
failed = [c for c in cases if c.find("failure") is not None or c.find("error") is not None]
for c in failed:
    node = c.find("failure") if c.find("failure") is not None else c.find("error")
    msg = (node.get("message") or "").replace("\n", " ")[:400]
    print(f"::error title={c.get('name')}::{msg}")
print(f"::notice title=AI test results::{len(cases) - len(failed)} passed, {len(failed)} failed")
summary = os.getenv("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a", encoding="utf-8") as f:
        f.write(f"## BirchBot AI tests\n**{len(cases) - len(failed)} passed, {len(failed)} failed**\n\n")
        for c in failed:
            f.write(f"- ❌ `{c.get('name')}`\n")
