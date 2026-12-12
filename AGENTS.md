# AGENTS.md - Cyber Portfolio

This file is for coding agents working on this public portfolio.

Human entry point:

```text
README.md
```

## Purpose

This repository is a public portfolio of cybersecurity, cloud, AI, and knowledge-system projects. Projects 7 and 8 are screenshot write-ups. Their source is not in this repo, so claims beyond the images rest on the written account.

Do not mix private R&D into the public portfolio. The unfinished home lab stays private until that work is done and intentionally published.

A project belongs here only when the artifact exists and the claim can be demonstrated from the repository.

## Project map

```text
01-detection-as-code/
02-llm-triage-hardened/
03-crown-jewel-triage/
04-identity-cloud-ir/
05-ai-agent-skills/
06-obsidian-second-brain/
07-neuply/
08-pip/
website/
```

## Documentation rule

Every public project page should answer:

1. What problem does this solve?
2. What did Manny Walker build?
3. What evidence is already in the repo?
4. What should a reader see in that evidence?
5. What does the project not prove?

Prefer:
- plain English before jargon
- one claim tied to a file that exists
- explicit limits
- explicit cost and safety warnings where a lab example could create charges

Do not add install, clone, fork, or setup guides to public pages.

## Claim rule

Never write a public claim just because it sounds plausible.

Before adding a claim:
- verify the file exists
- verify the command exists
- verify the backend/integration is actually implemented
- distinguish sample results from guarantees
- label future work as future work

Examples:
- do not claim Splunk conversion if only Elastic conversion exists
- do not claim private Muse hardware integrations in Project 6
- do not turn a documented test result into a universal security guarantee

## Public/private boundary

The public Second Brain is:
- Obsidian / Markdown
- agent charters
- workflows
- security guidance
- ADHD-friendly usage rules
- companion-memory patterns

Projects 7 and 8 are screenshot write-ups. Do not add source, test logs, or results that are not in the folder. Never add results, counts, or screenshots for work that has not been done.

Private Muse hardware, StackChan, Raspberry Pi gadget bridges, projection mapping, the unfinished home lab, and other unfinished experiments do not belong here until they are independently built, tested, and intentionally published.

## Project 5 skills

Reusable skills live at:

```text
05-ai-agent-skills/skills/<skill-name>/SKILL.md
```

Read the matching skill when relevant.

Useful review skills:
- `docs-readability-audit`
- `web-ui-audit`
- `repo-onboarding-audit`
- `builder-walkthrough`
- `companion-context`

## Before changing a project README

Verify every referenced path.

A project README walkthrough must not contain:
- nonexistent files
- unsupported command flags
- stale counts
- placeholder secrets that look real

## Safety

Cloud and offensive-security examples must stay inside owned or explicitly authorized labs.

Do not weaken scope checks or teardown instructions for convenience.

## Before handoff

- [ ] changed paths exist
- [ ] commands match the code's actual CLI
- [ ] counts match the sample data
- [ ] website copy matches README claims
- [ ] resume copy matches implemented artifacts
- [ ] no private R&D leaked into public docs
- [ ] third-party adaptations are attributed
