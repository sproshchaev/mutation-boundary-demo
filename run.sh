#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "$0")"

mvn -B "$@" clean test jacoco:report pitest:mutationCoverage
mvn -B "$@" -Pwith-boundary clean test jacoco:report pitest:mutationCoverage
python3 report.py
