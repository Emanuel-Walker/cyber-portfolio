# Detection-as-Code

All rights reserved. This page describes work that is already in the folder. See the repository [LICENSE](../LICENSE).

Security detection rules are software. This project tests them before they are treated as ready.

A rule in this folder is ready only when three things are true.

1. A written detection strategy sits next to the rule.
2. Malicious test events match the rule.
3. Benign test events do not match the rule.

A small converter then turns a Sigma rule into Elastic KQL. The converter targets Elastic only.

```mermaid
flowchart LR
    A[Sigma rule] --> B[Strategy file exists]
    B --> C[Attack events match]
    C --> D[Benign events stay quiet]
    D --> E[Workflow runs the gate]
    E --> F[Elastic KQL]
```

![Detection-as-Code pipeline](diagrams/detection_pipeline.svg)

**Skills shown:** detection engineering, Python, CI, Sigma, testing, technical documentation.

## What was built

The folder holds two Sigma rules, a written strategy for each rule, synthetic events, a Python test gate, a GitHub Actions workflow, and an Elastic converter.

The rules are:

- Suspicious PowerShell in-memory download (`code/rules/suspicious_powershell_download.yml`)
- Suspicious process access to LSASS (`code/rules/credential_dump_lsass.yml`)

Each rule has a matching strategy file with the same name and an `.ads.md` suffix. Both rules are marked experimental.

Attack-like events live in `code/tests/atomic_tests/`. Benign events live in `code/tests/benign/`. Flat telemetry samples live in `data/`.

The pipeline diagram is `diagrams/detection_pipeline.drawio`.

## How it works

`code/tests/test_detection_coverage.py` loads every Sigma file in `code/rules/`. It runs three checks on each rule.

1. The strategy file exists and is longer than a short stub.
2. Every event in the paired attack file matches the rule.
3. No event in the benign files matches the rule.

The folder has two rules. Three checks on each rule make six test cases.

The matcher in the test file reads the Sigma selections and condition. It is a small stand-in for a SIEM. It is not Elastic itself.

`code/.github/workflows/detection-ci.yml` is the gate as written. It checks rule YAML. It runs the tests. It writes one `.kql` file per rule.

`code/converters/sigma_to_elastic.py` prints the KQL. It maps a few older field names onto Elastic Common Schema names. The two rules in this folder already use Elastic field names.

## Evidence in the repo

The evidence is the two rules, the two strategy files, the synthetic events, the test file, the workflow file, and the converter.

`diagrams/detection_pipeline.svg` is the same diagram as `diagrams/detection_pipeline.drawio`, drawn for a dark page.

The test file states the three gates in its header. The workflow file shows the same gates as job steps. This folder does not include a saved test log with a pass count.

## What this does not prove

A match on these synthetic events is not a production detection. A live environment still needs its own telemetry, baselines, and tuning.

The converter writes Elastic KQL only.

The rules are experimental samples. They are not a full detection catalog.
