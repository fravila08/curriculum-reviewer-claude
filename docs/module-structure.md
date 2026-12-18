# Module structure

This is a summary. The canonical, detailed version (with full examples) is [`folder-structure.md`](../folder-structure.md) at the project root.

## Hierarchy

```
<Module>/
├── README.md                    module introduction and lesson links
├── <N>-<lesson-title>/          numbered lesson directories
│   ├── README.md                lesson overview, objectives, links
│   ├── 1-<lecture-title>.md     lectures, numbered in order of presentation
│   ├── 2-<lecture-title>.md
│   ├── assignments.md           one per lesson
│   └── page-resources/          images used by the lecture pages
```

Some modules (for example `Installfest/`) keep lectures and `assignments.md` directly in the module folder rather than in lesson subfolders. Skills should look at the actual layout before assuming.

## Module `README.md`

Introduces what students learn, highlights key concepts, and links to each lesson with a one-line description. Includes a "Technologies" badge section.

## Lesson `README.md`

Introduces the lesson, links to lectures and assignments, and lists objectives. Limit to at most 5 of each:

- **TLOs** (terminal learning objectives): what the student can do at the end.
- **ELOs** (enabling learning objectives): concepts to retain.

## Lecture

Numbered in order of presentation and following the standard template:

```md
# <Lecture Title>
## Introduction
## Lesson
### <Topic>
#### <Sub-Topic>
## External Resources   (optional)
## Conclusion
## [Assignments](./assignments.md)
```

`review-lecture` checks lectures against this template. See [review-lecture](./review-lecture.md).

## Assignments

One `assignments.md` per lesson, in the format described in [structure-assignments](./structure-assignments.md).

Note: `folder-structure.md` refers to an `assignments-structure.md` file that is not in this repo. The assignment format is documented in the skill and in this docs folder instead.
