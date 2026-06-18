# AI-Assisted Zettelkasten Template

A plain Markdown knowledge vault structure for combining:

- classic Zettelkasten notes written in your own words
- an LLM-maintained reference layer for concepts, sources, indexes, and synthesis
- lightweight project tracking and personal CRM files

This repository contains structure only. It has no personal notes, client work, raw sources, or private interactions.

## Folder Map

```text
inbox/        Fast capture. Temporary notes to process later.
daily/        One file per day. Journal, log, and end-of-day reflection.
notes/        Permanent atomic notes in your own words.
people/       Personal CRM. One file per person.
sources/      Literature/source notes for articles, books, papers, videos, etc.
concepts/     LLM-maintained reference pages.
projects/     Active or archived work threads.
synthesis/    Cross-cutting analysis across notes, concepts, and sources.
raw/          Immutable source material. Read-only once added.
_templates/   Obsidian/Templater-compatible note templates.
scripts/      Maintenance scripts.
```

System files:

- `CLAUDE.md` - operating manual for AI agents working in the vault
- `AGENTS.md` - short Codex/agent entry point pointing back to `CLAUDE.md`
- `_schema.md` - filename, frontmatter, and folder conventions
- `_index.md` - master catalog maintained by the AI
- `_log.md` - append-only operations log

## Basic Workflow

Capture quickly:

- Put rough thoughts in `inbox/`
- Add daily context to `daily/YYYY-MM-DD.md`
- Do not over-organize during capture

Distill later:

- Move durable personal ideas into `notes/`
- Move reference material into `sources/` or `concepts/`
- Move active work into `projects/`
- Update `_index.md`
- Append significant operations to `_log.md`

Ask an AI agent to help:

- "process my inbox"
- "ingest this article from raw/articles/"
- "debrief this conversation into people/"
- "what do I know about this topic?"
- "lint the vault"

The useful pattern is simple: dump messy context, then let the AI help with sorting, linking, indexing, and synthesis.

## Setup

1. Open this folder as an Obsidian vault.
2. Optional Obsidian plugins:
   - Templater
   - Dataview
   - Obsidian Web Clipper
3. Run an AI coding agent from the vault root.
4. Keep private vaults private. Publish only sanitized templates like this one.

## Lint

Run:

```sh
python3 scripts/vault_lint.py
```

The lint checks:

- broken wikilinks
- frontmatter schema issues
- index drift
- duplicate basenames
- stale inbox files
- stale concepts
- overdue people cadence
- empty files

## Privacy Rule

Do not publish your real vault unless you have intentionally removed private:

- people
- client names
- project details
- daily logs
- raw sources
- contact details
- financial details
- anything that would identify someone who did not consent

Use this repository as a clean public reference structure instead.
