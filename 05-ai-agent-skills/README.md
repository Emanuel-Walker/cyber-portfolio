# AI Agent Skills

All rights reserved. This page describes the skill files already in the folder. See the repository [LICENSE](../LICENSE).

A skill is a small instruction file that gives an agent one repeatable job. This project stores those jobs as folders instead of one long prompt.

```mermaid
flowchart LR
    A[Task] --> B{Skill trigger}
    B -->|match| C[Load SKILL.md]
    C --> D[Follow the workflow]
    D --> E[Quality check]
    E --> F[Handoff]
```

**Skills shown:** agent design, prompt architecture, technical writing, workflow automation, tool governance.

## What was built

The library in this folder has fifteen skills. Each one is a `SKILL.md` under `skills/<name>/`.

| Skill | What the file is for |
|---|---|
| `article-writing` | Long-form writing that leads with the concrete artifact |
| `brand-voice` | A voice profile built from local writing samples |
| `builder-walkthrough` | A beginner build guide for a technical project |
| `companion-context` | A companion agent split into memory, reasoning, tools, and interface |
| `content-engine` | Drafts that stay in review and are not published by the skill |
| `docs-readability-audit` | A plain-English check of technical docs |
| `drawio` | draw.io diagrams written as XML |
| `file-organizer` | A proposed folder cleanup for a Windows machine |
| `humanizer` | A rewrite that strips common AI-writing patterns |
| `obsidian` | Vault file operations and Obsidian links |
| `prompt-optimizer` | A tighter prompt. The skill does not run the task |
| `repo-onboarding-audit` | A check that a repo can be understood and changed safely |
| `ship-learn-next` | Practice reps drawn from learning material |
| `smart-ocr` | Text extracted from images with PaddleOCR |
| `web-ui-audit` | A review of access, mobile use, navigation, and clarity |

`skills/THIRD_PARTY_ATTRIBUTION.md` records what was adapted from other projects.

`scripts/install-skill.sh` and `scripts/install-skill.ps1` copy a skill folder into an agent setup. They are part of the library.

## How it works

A skill file states the job, when it applies, when it does not apply, the steps, and what a finished result looks like. The agent loads that file when the task matches the trigger.

The attribution note names the adapted material.

- `docs-readability-audit` and `web-ui-audit` follow patterns from Vercel Agent Skills, which that project licenses under MIT. The note says they were rewritten for this portfolio.
- `repo-onboarding-audit` is an original checklist. The note says the documentation shape was inspired by the Meta Muse Gadget SDK, which that project licenses under Apache-2.0.

The attribution file says adapted work keeps the upstream license and does not imply endorsement.

## Evidence in the repo

The evidence is the fifteen `SKILL.md` files and the attribution note. Each description above is taken from the opening of that file.

This folder does not include a saved transcript of an agent following a skill.

## What this does not prove

A skill file does not make a model correct. A person still has to review the output.

The library shows the instruction design. It does not show measured quality for every skill.

Third-party text keeps its own license. This page does not relicense those patterns.
