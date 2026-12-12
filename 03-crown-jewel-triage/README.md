# Crown Jewel Triage

All rights reserved. This page describes work that is already in the folder. See the repository [LICENSE](../LICENSE).

A severity label does not say how much the threatened asset matters. This project scores the asset first. It then ranks alerts and points each one at a tier playbook.

```mermaid
flowchart LR
    A[Alert] --> C[Priority engine]
    B[Asset inventory] --> C
    C --> D[Priority score]
    D --> E[Tier playbook]
```

The asset score uses four factors.

- business impact
- data sensitivity
- blast radius
- recovery cost

![Crown jewel asset tiers](diagrams/asset_tier_pyramid.svg)

**Skills shown:** SOC strategy, risk prioritization, Python, playbooks, business context.

## What was built

The scoring model is YAML plus two Python programs.

- `code/models/scoring_rubric.yaml` defines the four factors. Each factor is scored from 1 to 5. The sum maps to a tier.
- `code/models/key_asset_schema.yaml` describes an asset record.
- `code/example_asset_inventory.yaml` is a synthetic inventory.
- `code/example_alerts.jsonl` is a synthetic alert set.
- `code/crown_jewel_scorer.py` looks up the asset, recomputes the tier from the four scores, and ranks alerts.
- `code/run_prioritization.py` writes a queue with playbook links.

Priority in the sample queue is `severity_base` times `tier_multiplier`. The notes in the sample say that directly.

Six playbooks live in `playbooks/`. `playbooks/00-tier-definitions.md` names the tiers and the response times they use.

| Tier | Name | Response time in the tier file |
|---|---|---|
| 1 | Crown jewels | 15 minutes to detect, 2 hours to recover |
| 2 | High-trust identity | 15 minutes to detect, 2 hours to recover |
| 3 | Build and deploy | 30 minutes to detect, 4 hours to recover |
| 4 | SaaS data paths | 1 hour to detect, 8 hours to recover |
| 5 | Lateral stepping stones | 1 hour to detect, 8 hours to recover |
| 6 | Noise | 4 hour batch, 24 hours to recover |

`dashboards/grafana_crown_jewel_dashboard.json` is a Grafana dashboard definition titled "Crown Jewel Triage - SOC Prioritization". It has five panels, all grouped by tier: SLA conformance, MTTD, MTTR, queue depth, and false-positive rate. `dashboards/panel_definitions.md` explains those panels. The file is a definition. It is not a connected live board.

Diagrams: `diagrams/asset_tier_pyramid.drawio` and `diagrams/triage_flow.drawio`.

## How it works

The scorer does not trust a hand-set tier on the asset. It adds the four factor scores and maps that sum to a tier on every run. It then multiplies the alert severity base by the tier multiplier. Higher priority is more urgent. The queue lists a playbook for that tier.

The playbook answers a different question from the score. The score says how important the asset is. The playbook says what an analyst does next.

## Evidence in the repo

`examples/queue.sample.md` is a generated sample queue of six alerts. The order is the evidence.

`diagrams/asset_tier_pyramid.svg` and `diagrams/triage_flow.svg` are the same diagrams as the `.drawio` files beside them, drawn for a dark page.

1. Priority 40.0. Tier 1. A medium alert, `non_interactive_logon_anomaly`, on `prod-payment-settlement-01`.
2. Priority 24.0. Tier 2. A medium alert, `credential_stuffing_burst`, on the primary SSO tenant.
3. Priority 10.0. Tier 3. A low alert, `unsigned_build_artifact`, on the production build orchestrator.
4. Priority 7.0. Tier 6. A high alert, `powershell_encoded_command`, on a marketing laptop.
5. Priority 7.0. Tier 6. A high alert, `crypto_mining_signature`, on a dev sandbox cluster.
6. Priority 1.0. Tier 6. An informational alert, `honeypot_first_touch`, on a honeypot.

In that sample, a medium alert on the payment host outranks a high alert on a laptop.

## What this does not prove

The inventory is synthetic. A real organization would still need owners to set business impact, dependencies, recovery needs, and data sensitivity.

A Python score is not an objective fact. It repeats the rubric and the inventory.

The Grafana file does not show a live SOC dashboard. The sample queue is one run of the example data.
