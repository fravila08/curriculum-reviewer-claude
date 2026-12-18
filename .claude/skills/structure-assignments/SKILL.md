---
name: structure-assignments
description: Restructures a lesson's assignments.md into Practical Application (priority-ordered, about 1 hour, TA-graded, with a test suite) and Additional Retention Exercises, and makes `## [Assignments](./assignments.md)` the last section of each lecture. Use when asked to restructure, standardize, or add assignments for a lecture or module.
argument-hint: [lesson-folder or module-path]
---

# Structure Assignments

Students found the old flat "Part I / Part II" assignment lists overwhelming and unclear about what to finish by end of day. Rewrite each lesson's `assignments.md` so priorities are explicit, and link it from the lecture.

Work on `$ARGUMENTS` (a lesson folder or a module). If empty, ask which folder. Module layout is described in `folder-structure.md` at the project root.

## Two files change per lesson

### 1. `assignments.md`

Use this exact template:

```md
# Assignments

Assignments are referenced by the title of the lecture you just learned and ordered by level of priority, not difficulty. Please complete assignments from top to bottom for the lecture you are working on.

## 1 Intro to TDD w/ Pytest

### Practical Application (1 hour)

> These exercises MUST be completed before the next *lesson* to ensure you get practical application of the concepts being taught.
> Add your designated TA to your repository as a collaborator and send them the link to your repo through a Slack DM.

- <a href="https://github.com/Code-Platoon-Assignments/algo-linear-search-py.git" target="_blank" rel="noopener noreferrer">Assignment - Linear Search (Python)</a>: understand how to use Python functions to find an element within an iterable data structure while practicing TDD with Pytest.

### Additional Retention Exercises

> These assignments extend your understanding of the material. In this course you'll get what you put in.
> We highly encourage you to complete these exercises when time permits, in and out of class.

- <a href="https://github.com/Code-Platoon-Assignments/intro-to-pytest.git" target="_blank" rel="noopener noreferrer">Assignment - Test my Calculator</a>: instead of writing code to pass tests, you'll write Pytest tests to ensure the code works.
```

Rules:

- Header is `# Assignments`, followed by the short intro paragraph above.
- One `##` section per lecture, named `<number> <Lecture Title>` (e.g. `## 2 TDD w/ Jest`), not "Part I/II".
- Each section has `### Practical Application (1 hour)` then `### Additional Retention Exercises`, each with its blockquote callout.
- Practical Application holds exercises in **priority** order (not difficulty). They `must` be done before the next day. Additional Retention exercises `should` be done but are optional.
- Every assignment is an anchor tag with `target="_blank" rel="noopener noreferrer"`, followed by `: ` and a one-sentence description of what the student gets out of it.
- Every Practical Application assignment must have a unit test suite and be viewed, graded, and confirmed by a TA.
- The 1 hour is a soft target. For framework-heavy work (Django, React) it is fine for students to finish later that afternoon.

### 2. The lecture file

The last section of the lecture must be `## [Assignments](./assignments.md)`, linking to that lesson's `assignments.md`. Add it if missing; fix it if it is not last.

## Test suites for Practical Application assignments

If an assignment lacks a test suite, ask which type and framework to create before writing one:

- **Simple**: `print(add_two(2, 2) == 4)` (Python) or `addTwo(2, 2) === 4` (JS) in `test.py` / `test.js`
- **Unit**: Pytest (Python) or Jest (JS)
- **React**: Cypress e2e tests
- **Django**: Django `TestCase`, or DRF `APITestCase` for APIs

## Workflow

Repeat per lecture. **Get the user's approval or guidance at every numbered step; never batch several lectures without approval.** Use AskUserQuestion for choices.

1. Find the lecture markdown files and the existing `assignments.md` in the lesson folders. Summarize what exists.
2. Every lecture needs at least 1 assignment. If one is short, ask for a link to add, or whether to create one. If asked to create one, offer options that practice the material presented.
3. Ask which assignment(s) belong under `Practical Application`.
4. Clone each Practical Application assignment with `gh repo clone Code-Platoon-Assignments/<repo>` into a scratch location the user approves. The GitHub MCP (`get_file_contents`) may be used to inspect a repo first, e.g. to check for an existing test suite. If `gh` is missing or not authenticated, stop and ask the user how to proceed. Do not guess.
5. If a Practical Application assignment has no test suite, ask what type and framework to use, then create it.
6. Show the proposed `assignments.md` and the lecture's final `## [Assignments](./assignments.md)` change, and write them after approval.
