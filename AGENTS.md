# AGENTS.md - Codex Operating Notes

This repository is a public template for an AI-assisted Zettelkasten vault.

Read `CLAUDE.md` as the main operating manual and `_schema.md` as the schema authority before non-trivial edits.

## Core Rules

- Keep filenames lowercase, kebab-case, ASCII-only, and ending in `.md`.
- Use Obsidian wikilinks without `.md`: `[[slug]]`.
- Maintain `_index.md` when creating, renaming, or deleting non-fleeting content.
- Append significant operations to `_log.md`.
- Do not edit `raw/`; it is immutable source material.
- Do not edit `notes/` unless the user explicitly asks. Permanent notes are the user's own thinking.
- For `inbox/`, preserve useful content by moving it into a proper project, person, source, concept, or note before deleting temporary captures.
- Prefer flat project files at `projects/<slug>.md`; only create project subfolders when a project needs side files.

## Useful Checks

Run the vault lint before handing back structural work:

```sh
python3 scripts/vault_lint.py
```
