# Curriculum Reviewer

A Claude Code workspace for reviewing and standardizing Code Platoon curriculum modules. It provides two project skills:

| Skill | Command | What it does |
|---|---|---|
| [review-lecture](./docs/review-lecture.md) | `/review-lecture <lecture-path> <youtube-url>` | Checks a lecture against the standard template, watches its recorded video, and reports what differs |
| [structure-assignments](./docs/structure-assignments.md) | `/structure-assignments [lesson-folder]` | Rewrites a lesson's `assignments.md` into Practical Application and Additional Retention sections and links it from the lecture |

Both skills are review- and approval-driven: `review-lecture` never edits a lecture on its own, and `structure-assignments` pauses for your approval at every step.

## Quick start

1. Install the prerequisites: [Getting started](./docs/getting-started.md).
2. Configure video review (Gemini key, `ffmpeg`, `yt-dlp`): [Video review setup](./docs/video-review-setup.md).
3. Put a module folder (for example `Installfest/`) in the project root.
4. Start Claude Code in this directory and run a skill:

   ```
   /review-lecture Installfest/2-command-line-interface.md https://youtu.be/<video-id>
   /structure-assignments Installfest
   ```

## Documentation

| Doc | Contents |
|---|---|
| [Getting started](./docs/getting-started.md) | Prerequisites, installation, first run |
| [Video review setup](./docs/video-review-setup.md) | The `claude-video` plugin, Gemini vs. local engines, API key, dependencies |
| [review-lecture](./docs/review-lecture.md) | Inputs, steps, report format, example |
| [structure-assignments](./docs/structure-assignments.md) | Target `assignments.md` template, rules, per-lecture workflow |
| [Module structure](./docs/module-structure.md) | How a curriculum module, lesson folder and lecture are laid out |
| [Project layout](./docs/project-layout.md) | What each file and folder in this repo is for, and how to add a skill |
| [Troubleshooting](./docs/troubleshooting.md) | Known errors (503, 429, wrong-language captions) and fixes |

## Project layout

```
curriculum-reviewer/
├── README.md                 this file
├── CLAUDE.md                 context Claude Code loads every session
├── folder-structure.md       canonical module/lesson/lecture structure
├── docs/                     project documentation
├── .claude/skills/
│   ├── review-lecture/SKILL.md
│   └── structure-assignments/SKILL.md
├── .env, .env.example        local secrets (never commit .env)
└── <Module>/                 curriculum content, e.g. Installfest/
```

## Security notes

- `.env` holds your API key. Do not commit, paste, or share it.
- Gemini receives the video when it is used. For private videos or anything that must stay on your machine, use the local engine. See [Video review setup](./docs/video-review-setup.md#choosing-an-engine).
