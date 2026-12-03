from difflib import unified_diff
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def summarize(scenario):
    directory = Path("target") / scenario
    suites = [
        ET.parse(path).getroot()
        for path in sorted((directory / "surefire-reports").glob("TEST-*.xml"))
    ]
    tests = sum(int(suite.attrib["tests"]) for suite in suites)
    skipped = sum(int(suite.attrib["skipped"]) for suite in suites)
    coverage = ET.parse(directory / "site/jacoco/jacoco.xml")
    branches = coverage.find(
        ".//class[@name='demo/DiscountPolicy']/method[@name='discountPercent']"
        "/counter[@type='BRANCH']"
    )
    if branches is None:
        raise ValueError("JaCoCo branch counter was not found")
    covered = int(branches.attrib["covered"])
    total = covered + int(branches.attrib["missed"])

    mutants = ET.parse(directory / "pit-reports/mutations.xml").getroot()
    statuses = {}
    for mutation in mutants:
        target = (mutation.findtext("mutatedClass"), mutation.findtext("mutatedMethod"))
        if target != ("demo.DiscountPolicy", "discountPercent"):
            raise ValueError(f"unexpected mutation target: {target}")
        operator = mutation.findtext("mutator").rsplit(".", 1)[-1]
        if operator in statuses:
            raise ValueError(f"multiple mutants for {operator}")
        statuses[operator] = mutation.attrib["status"]
        if scenario == "after" and operator == "ConditionalsBoundaryMutator":
            killer = mutation.findtext("killingTest") or ""
            if "demo.DiscountPolicyBoundaryTest" not in killer or "atThreshold" not in killer:
                raise ValueError(f"unexpected killing test: {killer!r}")
    if len(statuses) != 2:
        raise ValueError(f"expected two mutants, got {len(statuses)}")
    return (
        f"{scenario}: tests={tests} skipped={skipped} branches={covered}/{total} "
        f"boundary={statuses['ConditionalsBoundaryMutator']} "
        f"negate={statuses['NegateConditionalsMutator']}\n"
    )


actual = "".join(summarize(scenario) for scenario in ("before", "after"))
expected = Path("expected.txt").read_text(encoding="utf-8")
print(actual, end="")
if actual != expected:
    sys.stderr.writelines(unified_diff(
        expected.splitlines(keepends=True),
        actual.splitlines(keepends=True),
        fromfile="expected.txt",
        tofile="measured",
    ))
    sys.exit(1)
