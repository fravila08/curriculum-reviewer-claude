# Project layout

```
curriculum-reviewer/
├── README.md
├── CLAUDE.md
├── folder-structure.md
├── docs/
├── .claude/
│   └── skills/
│       ├── review-lecture/SKILL.md
│       └── structure-assignments/SKILL.md
├── .env
├── .env.example
└── <Module>/            e.g. Installfest/
```

| Path | Purpose |
|---|---|
| `README.md` | Entry point and index of the docs |
| `CLAUDE.md` | Context Claude Code loads at the start of every session: layout, skills summary, tooling, conventions, status |
| `folder-structure.md` | Canonical curriculum module structure |
| `docs/` | These documentation pages |
| `.claude/skills/<name>/SKILL.md` | One project skill per folder |
| `.env`, `.env.example` | Local secrets and a template. Never commit `.env` |
| `<Module>/` | Curriculum content being reviewed. Not always present |

The folders `.venv/` and any scratch scripts such as `test-gemini.py` are local helpers for testing the Gemini key. They are not part of the skills.

## How skills are discovered

Claude Code finds project skills at `.claude/skills/<skill-name>/SKILL.md`. The folder name must be lowercase `skills`. macOS file systems ignore case, so renaming `SKILLS` to `skills` needs a two-step rename:

```bash
mv SKILLS skills_tmp && mv skills_tmp skills
```

Each `SKILL.md` starts with YAML frontmatter:

```md
---
name: my-skill
description: What it does and when to use it. Claude uses this to decide when to run it automatically.
argument-hint: <arg1> [arg2]
---
```

Arguments typed after the command are available to the skill as `$ARGUMENTS`. Add `disable-model-invocation: true` to the frontmatter if a skill should only run when you type its command. Both current skills allow automatic invocation.

## Adding a new skill

1. Create `.claude/skills/<name>/SKILL.md` with frontmatter and clear steps.
2. State dependencies and what to do if one is missing (stop and ask, do not guess).
3. Define the output format, and which steps need user approval.
4. Run `/reload-plugins` or restart Claude Code, then type `/` to confirm it appears.
5. Document it in `docs/` and add it to the tables in `README.md` and `CLAUDE.md`.

## Conventions

- Lectures are the source of truth. Report differences, never silently rewrite.
- Ask before creating assignments or test suites, and ask which framework to use.
- Never read, print, or commit `.env`.
