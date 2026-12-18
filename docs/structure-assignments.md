# structure-assignments

Restructures a lesson's `assignments.md` so students know exactly what to finish and in what order, and makes sure every lecture links to it.

Skill file: [`.claude/skills/structure-assignments/SKILL.md`](../.claude/skills/structure-assignments/SKILL.md)

## Why

The old flat "Part I / Part II" lists overwhelmed students and were often not in priority order. The new format ties assignments to lectures, separates must-do from should-do, and sets a time expectation.

## Usage

```
/structure-assignments [lesson-folder or module-path]
```

Example: `/structure-assignments Installfest`. With no argument the skill asks which folder.

## Two files change per lesson

### 1. `assignments.md`

```md
# Assignments

Assignments are referenced by the title of the lecture you just learned and ordered by level of priority, not difficulty. Please complete assignments from top to bottom for the lecture you are working on.

## 1 Intro to TDD w/ Pytest

### Practical Application (1 hour)

> These exercises MUST be completed before the next *lesson* ...
> Add your designated TA to your repository as a collaborator and send them the link through a Slack DM.

- <a href="https://github.com/Code-Platoon-Assignments/algo-linear-search-py.git" target="_blank" rel="noopener noreferrer">Assignment - Linear Search (Python)</a>: what the student gets out of it.

### Additional Retention Exercises

> These assignments extend your understanding of the material ...

- <a href="..." target="_blank" rel="noopener noreferrer">Assignment - Test my Calculator</a>: what the student gets out of it.
```

Rules:

- One `##` section per lecture, named `<number> <Lecture Title>`, not "Part I/II".
- **Practical Application (1 hour):** exercises in priority order (not difficulty). They must be done before the next day. Each needs a unit test suite and is viewed, graded and confirmed by a TA.
- **Additional Retention Exercises:** optional but encouraged.
- Every assignment is an anchor tag with `target="_blank" rel="noopener noreferrer"`, followed by a one-sentence description of what the student gets out of it.
- The 1 hour is a soft target. For framework-heavy work (Django, React) finishing later that afternoon is fine.

### 2. The lecture file

The last section must be `## [Assignments](./assignments.md)`, linking to that lesson's `assignments.md`.

## Test suites

If a Practical Application assignment has no tests, the skill asks which type and framework to create:

| Type | Used for |
|---|---|
| Simple | `print(add_two(2, 2) == 4)` (Python) or `addTwo(2, 2) === 4` (JS) in `test.py` / `test.js` |
| Unit | Pytest (Python), Jest (JavaScript) |
| End-to-end | Cypress for React assignments |
| Django | `TestCase`, or DRF `APITestCase` for APIs |

## Workflow

Repeat per lecture. **Every numbered step needs your approval or guidance, and lectures are never batched without asking.**

1. Find the lecture files and the existing `assignments.md`, and summarize what exists.
2. Every lecture needs at least one assignment. If one is short, the skill asks for a link or offers to create one, proposing options that practice the material.
3. You choose which assignments are Practical Application.
4. Each Practical Application assignment is cloned with `gh repo clone Code-Platoon-Assignments/<repo>` into a location you approve. The GitHub MCP may be used to inspect a repo first. If `gh` is missing or not authenticated, the skill stops and asks.
5. If an assignment has no test suite, you pick the type and framework and the skill creates it.
6. The skill shows the proposed `assignments.md` and the lecture's Assignments link, and writes them after you approve.
