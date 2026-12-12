# Identity-First AWS Incident Response Lab

All rights reserved. This page describes work that is already in the folder. See the repository [LICENSE](../LICENSE).

Cloud incidents often abuse valid identities and API calls. This project holds a disposable lab design, five controlled identity scenarios, custom detections, an offline demo, a coverage matrix, and a written tabletop.

```mermaid
flowchart LR
    A[Terraform lab] --> B[Controlled identity scenario]
    B --> C[CloudTrail telemetry]
    C --> D[GuardDuty]
    C --> E[Elastic detection]
    C --> F[Panther detection]
    D --> G[Coverage matrix]
    E --> G
    F --> G
```

![AWS identity lab architecture](diagrams/lab_architecture.svg)

**Skills shown:** AWS security, Terraform, IAM, CloudTrail, detection engineering, incident response.

## What was built

`terraform/` defines the lab. The files cover the network, IAM, compute, storage, secrets, and GuardDuty. `terraform/teardown.sh` destroys that lab and then checks for leftover buckets, parameters, and the GuardDuty detector.

`attacks/` holds five scenarios. Each script calls `attacks/_lib/safety.py` and stops unless that check accepts the account.

| Scenario | Folder | What the script models |
|---|---|---|
| 01 OAuth token theft | `attacks/01-oauth-token-theft/` | A long-lived token is read, an access key is created, and the identity lists IAM users |
| 02 Non-human privilege escalation | `attacks/02-nhi-privilege-escalation/` | An over-privileged role chains into another role |
| 03 Cross-tenant session anomaly | `attacks/03-cross-tenant-session-anomaly/` | A valid session enumerates from an unusual client |
| 04 SaaS-to-S3 read burst | `attacks/04-saas-to-s3-exfiltration/` | Valid credentials read many synthetic objects |
| 05 IAM persistence | `attacks/05-guardduty-silent-iam/` | An access key is created and a managed policy is attached, then the scenario cleans up |

Detections sit beside the scenarios.

- Elastic rules in `detections/elastic_detection_rules/`
- Panther rules in `detections/panther_rules/`
- Athena hunting queries in `detections/cloudtrail_hunting_queries.sql`
- `detections/demo_iam_detection.py` mirrors the access-key rule offline
- Two demo events live in `attacks/demo_events/`

`detections/detection_matrix.md` compares GuardDuty with the custom rules across the five scenarios.

`tabletop/scattered_spider_tabletop.md` is a 90-minute tabletop. It walks a stolen-identity incident hour by hour and records decision points for a small group of analysts and engineers.

Diagrams: `diagrams/lab_architecture.drawio`, `diagrams/attack_scenarios.drawio`, and `diagrams/detection_coverage_matrix.drawio`. The `.svg` file beside each one is that same diagram, drawn for a dark page.

## How it works

The lab is meant to emit CloudTrail for identity API calls. Each scenario performs a small, named sequence and names the CloudTrail actions it expects. Custom Elastic and Panther rules look for those patterns. Athena queries in the SQL file are the third custom view. GuardDuty is the native control in the comparison.

The offline demo does not call AWS. It applies the core conditions of `detections/elastic_detection_rules/iam_access_key_creation.yml` to a local JSON event. The suspicious sample is `attacks/demo_events/create_access_key.json`. The quiet sample is `attacks/demo_events/list_buckets.json`. The script skips allowlisted users and alerts on access-key creation, password-policy changes, and a short list of high-privilege policies.

The safety helper is the scope check. The teardown script is the cleanup path. Both are in the repo so the lab design includes a stop and a destroy step.

## Evidence in the repo

The coverage matrix is the written result. It says all five scenarios were run in a lab with GuardDuty on. These are the totals it records.

| Tool | What the matrix records |
|---|---|
| GuardDuty default, with S3 protection | 0 clean catches, 1 partial |
| GuardDuty with all protection plans | 0 clean catches, 3 partials |
| Custom Athena | 5 of 5 |
| Custom Elastic | 5 of 5 |
| Custom Panther | 5 of 5 |

The matrix marks custom Athena, Elastic, and Panther as a catch on every scenario. It marks GuardDuty as a miss or a partial, and it names the finding types and the preconditions. Anomaly findings need a baseline the matrix says a fresh lab does not have. One GuardDuty finding depends on whether the caller is outside AWS address space.

The matrix is a document in the repo. This page does not add a new lab run.

## What this does not prove

The matrix is one lab write-up. It does not prove that GuardDuty misses these patterns in every account.

The offline demo is not a full query engine. It mirrors one rule.

A cloud lab can create charges. The scenarios are for the lab account the safety check accepts. They are not a production incident-response program.
