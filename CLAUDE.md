# CLAUDE.md - Operating Manual for the Vault

This vault combines two layers:

1. Classic Zettelkasten: permanent notes written by the human, in their own words.
2. LLM wiki: source notes, concept pages, indexes, and synthesis maintained with AI assistance.

The human writes seeds. The AI expands, links, catalogs, and maintains.

## Folder Map

| Folder | Owner | Purpose |
|---|---|---|
| `inbox/` | human writes, AI processes | Fast capture. Temporary notes waiting to be sorted. |
| `daily/` | human writes, AI may append | Daily log and reflection. |
| `notes/` | human writes | Atomic permanent notes. Touch only when explicitly asked. |
| `people/` | human writes, AI maintains | Personal CRM entries. |
| `sources/` | hybrid | Literature/source notes for consumed material. |
| `concepts/` | AI writes, human curates | Reference pages for reusable concepts. |
| `projects/` | hybrid | Active, paused, done, or archived work threads. |
| `synthesis/` | AI writes | Cross-cutting analysis across the vault. |
| `raw/` | human dumps, AI reads | Immutable source material. Never edit. |
| `_templates/` | shared | Templates for each note type. |

System files:

- `_index.md` - master catalog. Update when non-fleeting files are created, renamed, or deleted.
- `_log.md` - append-only record of significant operations.
- `_schema.md` - frontmatter and naming conventions.

## Naming

- Filenames are lowercase, kebab-case, ASCII-only, and end in `.md`.
- Use Obsidian wikilinks: `[[note-name]]`.
- Do not include `.md` in wikilinks.
- For people, prefer `firstname-lastname.md` when known.
- For projects, default to `projects/<slug>.md`.

## Workflows

### Capture

Triggered by a quick thought or user command such as `capture: ...`.

1. Save to `inbox/<short-slug>.md`.
2. Do not expand or over-organize.

### Process Inbox

For each file in `inbox/`:

1. Read it.
2. Propose a destination:
   - `notes/` for durable personal insight
   - `concepts/` for reference material
   - `sources/` for source/literature notes
   - `people/` for contact context
   - `projects/` for active work
   - delete only if useless
3. After confirmation, move or expand it.
4. Update `_index.md` and `_log.md`.

### Ingest Source

When a new article, paper, book, post, or video is added:

1. Keep the raw material in `raw/`.
2. Create a `sources/<slug>.md` note.
3. Extract key claims, entities, and related concepts.
4. Propose concept stubs or updates.
5. Update `_index.md` and `_log.md`.

### Debrief Person

After a conversation:

1. Open or create the relevant file in `people/`.
2. Add an interaction entry with date, context, discussion, and follow-ups.
3. Update `last_contact` and `next_action`.
4. Link related people, concepts, or projects.
5. Append to `_log.md`.

### Query

For questions about the vault:

1. Read `_index.md` first.
2. Read the most relevant notes, concepts, sources, projects, and synthesis pages.
3. Answer with wikilink citations where useful.
4. If the answer becomes durable, propose a new `synthesis/` page.

### Lint

Run:

```sh
python3 scripts/vault_lint.py
```

Report broken links, schema issues, index drift, duplicate basenames, stale inbox files, stale concepts, overdue people cadence, and empty files.

## Human vs AI Boundary

The human owns meaning and judgment.

The AI owns maintenance work:

- indexing
- linking
- extracting
- summarizing
- schema checking
- synthesis drafts

Do not rewrite the human's permanent notes unless explicitly asked.
