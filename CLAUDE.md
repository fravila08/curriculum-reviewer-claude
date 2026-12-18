# Curriculum Reviewer

Workspace for reviewing and standardizing Code Platoon curriculum: lectures (markdown), their recorded videos (YouTube), and the assignments attached to each lesson.

## Layout

- `folder-structure.md`: canonical structure of a curriculum module (module `README.md`, numbered lesson folders, lecture format, one `assignments.md` per lesson). Read it before touching any module.
- `.claude/skills/review-lecture/SKILL.md`: `/review-lecture <lecture-path> <youtube-url>`
- `.claude/skills/structure-assignments/SKILL.md`: `/structure-assignments [lesson-folder or module-path]`
- `.env`: holds secrets (e.g. `GEMINI_API_KEY`). Never read, print, or commit it. `.env.example` shows the expected variables.

Module content (e.g. an `Installfest/` folder) is dropped into this directory when it is being worked on. It is not always present.

## Skills

Both skills can be invoked manually or triggered automatically by a matching request.

### review-lecture
Compares a lecture to its video. Checks the lecture against the standard template (Introduction, Lesson with `###`/`####` topics, optional External Resources, Conclusion, final `## [Assignments](./assignments.md)`). Downloads the video locally with `watch:watch --engine local`, generates a transcript with `gen_transcript.py`, and extracts screenshots with `ffmpeg`. Writes `lecture-reviewer-findings/findings.md` (content in the lecture but not the video and vice versa, suggested additions, and a proposed restructure), `transcript.txt`, and `screenshots/` at the project root, then asks the user to review them. The lecture is always the source of truth. Review only: it edits the lecture (and copies screenshots into the lesson's `resources/`) only after the user approves the proposed restructure. A new run asks before overwriting an existing `lecture-reviewer-findings/`.

### structure-assignments
Rewrites each lesson's `assignments.md` into one section per lecture (`## <number> <Lecture Title>`), each with `### Practical Application (1 hour)` (priority-ordered, must be done before the next lesson, needs a unit test suite, TA-graded) and `### Additional Retention Exercises` (optional). Every assignment is an anchor tag with `target="_blank" rel="noopener noreferrer"` plus a one-sentence description. It also makes `## [Assignments](./assignments.md)` the last section of each lecture. Requires user approval at every step, one lecture at a time.

## Tooling and setup (completed 2026-12-18)

| Tool | Used for | State |
|---|---|---|
| `watch:watch` skill (`claude-video` plugin, marketplace `bradautomates/claude-video`) | Watching lecture videos | Installed; Gemini engine configured |
| Gemini API key | Lets Gemini watch YouTube videos directly | Stored in `~/.config/watch/.env` (`setup.py --engine gemini` reported ready) |
| `ffmpeg`, `yt-dlp` (Homebrew) | Local video download (`--engine local`), screenshot extraction, non-YouTube URLs | Installed |
| `gen_transcript.py` (`youtube_transcript_api`, in `.venv`) | Accurate timestamped English transcript: `python3 gen_transcript.py <video-id> [output-path]` | Working |
| `gh` CLI | Cloning assignment repos from `Code-Platoon-Assignments` | Installed, logged in |
| GitHub MCP | Inspecting repos (e.g. checking for tests) | Connected |

Notes:
- Gemini sends the video to Google. For private videos, or anything that must stay local, use `--engine local`. The watch skill never switches engines silently; if Gemini fails, tell the user and ask before rerunning locally.
- Clone assignments with `gh repo clone Code-Platoon-Assignments/<repo>` into a location the user approves. The GitHub MCP is for inspection, not cloning.
- Skills must live in lowercase `.claude/skills/<name>/SKILL.md`. macOS is case-insensitive, so be careful when renaming `SKILLS`/`skills`.

## Status

`/review-lecture` was run end to end on 2026-12-18 (`08-Agents-as-Tools/1-working-w-llms/1-what-are-llms.md`). Findings: the Gemini engine returned HTTP 503 (high demand) on both `gemini-3.6-flash` and `gemini-3.7-flash`, and the watch skill's own captions were auto-translated Arabic for an English video, so the skill now uses the local download plus `gen_transcript.py`. The rewritten file-output workflow was rerun successfully the same day (findings in `lecture-reviewer-findings/`), and the approved restructure items were then applied to that lecture. `/structure-assignments` is **not yet tested**: run it on a lesson folder and fix any gaps found.

## Conventions

- Treat lectures as the source of truth; report differences, do not silently rewrite.
- Ask before creating assignments or test suites, and ask which framework (Pytest/Jest, Cypress for React, Django `TestCase`/DRF `APITestCase`).
- Do not commit or share `.env` contents.
