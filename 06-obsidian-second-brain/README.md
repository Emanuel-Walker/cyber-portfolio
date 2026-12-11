# Obsidian Second Brain

All rights reserved. This page describes the design and files already in the folder. See the repository [LICENSE](../LICENSE).

This project is a local-first knowledge system. Notes stay in Markdown. A vault agent maintains files. A companion agent talks with the person and sends durable notes back as a capture the vault agent can review.

![Second Brain architecture](assets/system-architecture.svg)

**Vault agent = worker.** It reads and maintains files under a written charter.

**Companion agent = daily interface.** It sees a short context pack, not the whole vault.

![Example Obsidian vault graph](assets/vault-graph-example.png)

The graph image is an example of what a mature vault can look like. The repo does not include a filled personal vault.

## What was built

The folder holds diagrams, three agent charters, and two bootstrap scripts.

Diagrams:

- `assets/system-architecture.svg`
- `assets/daily-loop.svg`
- `assets/finished-vault.svg`
- `assets/vault-graph-example.png`

Charters:

- `vault-agent/templates/AGENTS.md.template` for a generic vault agent, including Codex or Cursor
- `vault-agent/templates/CLAUDE.md.template` for Claude Code
- `vault-agent/templates/CODEX.md.template` for Codex

Scripts:

- `vault-agent/scripts/bootstrap-vault.sh`
- `vault-agent/scripts/bootstrap-vault.ps1`

The shell script creates this folder set and copies one charter into place.

```text
00-Inbox
01-Daily-Notes
02-People
03-Projects
04-Areas
05-Resources
06-Archive
07-Attachments
08-AI-History
09-Dreams
10-Study
99-MOC
99-System
Legacy
```

`claude` copies the Claude charter. `codex`, `generic`, and `cursor` copy the AGENTS charter. The script also writes a short local skills index if that file is missing.

## How it works

The charter makes the vault agent a worker. It may organize, link, summarize, draft, and maintain Markdown when asked. It is not the daily companion.

The charter sets these boundaries.

- It does not invent missing personal facts.
- It does not delete or move files without approval.
- Unknown notes go to `00-Inbox/`.
- `Legacy/` stays unread unless that session allows it.
- Passwords, API keys, private keys, recovery codes, and financial credentials stay out of the vault.
- At the end of a task it reports the files it changed.

The folder table in the charter sets read and write rights per folder. Archive is read-only unless a move is approved. Attachments are not deleted without approval.

The design keeps the system easy to restart. A missed day does not require backfilled notes. The next step is one action, not a full plan. The companion receives a curated pack. Durable updates return as a vault capture for the worker to review.

The daily loop diagram shows that capture, process, and recall cycle.

## Evidence in the repo

The evidence is the three charters, the two scripts, and the four images. The charter text is the source for the rules above. The script is the source for the folder list.

There is no populated vault in this folder. There is no measured result for recall, review time, or note volume.

## What this does not prove

A charter does not force an agent to obey it.

Local Markdown does not make a hosted model private. Any file a hosted agent reads can be sent to that provider during the task.

More notes do not by themselves improve reasoning. A larger graph is not a better system.

Obsidian Sync is optional in the design. Sync is not a backup. The repo does not include a running sync setup.
