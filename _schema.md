# _schema.md - Conventions Reference

This file is the schema authority for the vault.

## Filename Rules

- Lowercase, kebab-case, `.md` extension.
- ASCII only.
- No timestamps in filenames, except daily notes.
- Daily notes: `daily/YYYY-MM-DD.md`.
- Projects: `projects/<slug>.md` by default.
- Wikilinks use Obsidian syntax: `[[slug]]`.

## `notes/<slug>.md`

```yaml
---
type: note
status: seedling
created: YYYY-MM-DD
updated: YYYY-MM-DD
related: []
---
```

Permanent notes should contain one idea in the human's own words. Prefer claim-shaped titles over topic labels.

## `people/<slug>.md`

```yaml
---
type: person
name: ""
role: ""
company: ""
focus: []
met_at: ""
met_on: ""
intro_by: ""
last_contact: ""
cadence: ""
next_action: ""
related_people: []
related_concepts: []
links: []
---
```

Suggested sections:

```markdown
## Snapshot

## Interactions

## Notes
```

## `sources/<slug>.md`

```yaml
---
type: source
title: ""
author: ""
year: 0
medium: article
url: ""
status: to-read
rating: 0
raw: ""
---
```

Suggested sections:

```markdown
## TL;DR

## Key claims

## Quotes

## My takeaways

## Related
```

## `concepts/<slug>.md`

```yaml
---
type: concept
aliases: []
maintained_by: llm
last_lint: YYYY-MM-DD
sources: []
related_concepts: []
---
```

Suggested sections:

```markdown
## Definition

## Why it matters

## Key properties

## Variations / debates

## See also
```

## `projects/<slug>.md`

```yaml
---
type: project
status: active
started: YYYY-MM-DD
ended: ""
stakeholders: []
---
```

Status values:

- `active`
- `paused`
- `done`
- `archived`

Suggested sections:

```markdown
## Goal

## Status

## Open questions

## Decisions

## Log
```

## `synthesis/<slug>.md`

```yaml
---
type: synthesis
question: ""
last_updated: YYYY-MM-DD
draws_from: []
---
```

Synthesis pages answer durable cross-vault questions and cite source pages with wikilinks.

## `daily/YYYY-MM-DD.md`

No required frontmatter.

Suggested sections:

```markdown
## Captures

## People

## Read / consumed

## End of day
```

## `inbox/*.md`

No required frontmatter. These are temporary captures.

## `raw/`

Immutable source material. Do not edit once added.

## Wikilinks

- `[[slug]]` links to `slug.md` anywhere in the vault.
- `[[slug|display text]]` uses custom display text.
- Do not include `.md` in wikilinks.
- If basenames collide, use a folder-qualified link such as `[[people/jane-doe]]`.
