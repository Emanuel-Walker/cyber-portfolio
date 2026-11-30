# Cyber Portfolio

[![Built by @learnfrommanny](https://img.shields.io/badge/Built%20by-%40learnfrommanny-0b1f33)](https://github.com/Emanuel-Walker)

> **All rights reserved, view only.** This repository is public so you can read it. Nothing here is licensed for copying, reuse, or redistribution. Any clone, download, or install steps describe how Manny runs it, and they do not grant you rights. See [LICENSE](https://github.com/Emanuel-Walker/cyber-portfolio/blob/main/LICENSE).

**Emanuel Walker, AI cybersecurity builder**  
Cybersecurity · AI Security · Detection Engineering · Home Lab · Cloud Security (in progress)

[Interactive portfolio](https://emanuel-walker-cyber.walkwithemanuel.chatgpt.site)

## What this is

Seven projects. Six are finished and you can reproduce them. One is a write-up of my live home lab, with a cloud piece that is planned and not built yet.

Each project has **one human front door**:

```text
PROJECT/README.md
```

That README explains:
- the problem
- what I built
- the architecture
- how to reproduce it from zero
- expected results
- troubleshooting
- limits
- a resume starter

No separate quickstart. No separate "start here." No separate resume guide.

Supporting Markdown remains only when it is part of the project itself, such as a detection strategy, playbook, prompt, sample result, or skill definition. You should never need to hunt through those files to find the build instructions.

## Projects

| Project | What it demonstrates | Open |
|---|---|---|
| **1. Detection-as-Code** | Test security rules like software before shipping them | [README](01-detection-as-code/README.md) |
| **2. LLM Triage Hardening** | Treat attacker-controlled text as an AI trust boundary | [README](02-llm-triage-hardened/README.md) |
| **3. Crown Jewel Triage** | Prioritize alerts by business impact, not severity alone | [README](03-crown-jewel-triage/README.md) |
| **4. AWS Identity IR Lab** | Reproduce identity-focused cloud detections in a disposable lab | [README](04-identity-cloud-ir/README.md) |
| **5. AI Agent Skills** | Turn repeated prompting into reusable, scoped agent workflows | [README](05-ai-agent-skills/README.md) |
| **6. Obsidian Second Brain** | Build a local-first knowledge system with worker and companion agents | [README](06-obsidian-second-brain/README.md) |
| **7. Maniverse AI Lab** | A private home server where three AI helpers work in a chat room I built, locked down and tested | [README](07-maniverse-ai-lab/README.md) |

## Start here: the Maniverse AI Lab

If you read one project, read [Project 7](07-maniverse-ai-lab/README.md). It is my live home lab. It has screenshots, a plain-English tour and a list of the skills I used. The live code stays private. The Azure cloud part at the end is a plan, and it is labeled that way.

## If you are a recruiter

You do not need to run everything.

For each project, read:

1. the first screen
2. the architecture visual
3. the **Resume starter**
4. the **What this proves / does not prove** section

If you want one technical sample, start with **Crown Jewel Triage** or **Detection-as-Code**. The interactive website below shows projects 1 to 6.

## If you want to build one

Open that project’s README.

The walkthrough starts from the real prerequisite:

```text
install the tool
-> get the files if needed
-> run the first test
-> see expected output
-> break/change something
-> prove you understand it
```

Git is optional for beginners.

When project files are required, the README shows both:

```text
Code -> Download ZIP
```

and the developer clone path.

## If you want to use one on your resume

Do not copy my project and claim the original build.

Use the project as a reproducible lab.

Then document what **you** did:

- what you changed
- what you tested
- what result you measured
- what failed
- what you learned

Each project README includes a resume starter you can adapt after doing the work.

## Scope

All included example data is synthetic.

Cloud and attack simulations belong only in systems you own or are explicitly authorized to test.

AI outputs still require human review.

A lab result is not a production guarantee.

## About me

- AI cybersecurity builder
- M.S. Cybersecurity and Information Assurance
- CompTIA Security+
- CompTIA CySA+
- CompTIA SecurityX (CASP+)
- Author of *UNSHAKEN: Finding God's Strength When Life Trembles*

## License

All rights reserved, view only. See [LICENSE](LICENSE).

Copies, forks and derivatives must keep [NOTICE](NOTICE) and credit [@learnfrommanny](https://github.com/Emanuel-Walker).

Third-party material keeps its own license. Earlier versions released under the MIT license remain under that license.
