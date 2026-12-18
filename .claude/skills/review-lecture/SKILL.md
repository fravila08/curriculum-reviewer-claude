---
name: review-lecture
description: Reviews a curriculum lecture markdown file against the standard lecture template and compares it to its recorded YouTube video, reporting mismatches (the lecture is the source of truth) and suggesting additions. Use when asked to review, audit, or compare a lecture with its video.
argument-hint: <lecture-path> <youtube-url>
---

# Review Lecture

Compare a written lecture to the video of it being delivered, and report what differs. This skill is **review only**: do not edit the lecture unless the user asks afterwards.

## Inputs

Parse `$ARGUMENTS`:

1. **Lecture path**: the markdown file to review (e.g. `Installfest/1-preparing-your-machine.md` or `<N-lesson>/README.md`). Module layout is described in `folder-structure.md` at the project root.
2. **Video URL**: the YouTube URL matching this lecture.

If either is missing or the file does not exist, ask the user before continuing.

## Dependency

Use the `watch:watch` skill (from the `claude-video` plugin, `/watch`) to view the video. If it is not available, stop and tell the user. Offer to continue from a transcript they supply instead. Do not guess at the video's contents.

## Lecture template

Every lecture must follow this structure:

```md
# <Lecture Title>

## Introduction

[paragraph holding an introduction to the material and what you'll gain by learning the material]

## Lesson

### <Topic>

#### <Sub-Topic>

#### <Sub-Topic>

### <Topic>

#### <Sub-Topic>

## External Resources (only if any)

## Conclusion

## [Assignments](./assignments.md)
```

Topics (`###`) and sub-topics (`####`) vary in number and name. `## External Resources` is optional; every other heading is required and must appear in this order. `## [Assignments](./assignments.md)` must be the last section.

## Steps

1. **Structure check.** Read the lecture and compare its headings to the template. Note missing, misordered, misnamed, or extra sections.
2. **Watch the video** with the `watch:watch` skill. Note the major topics, demos, commands, and concepts, with timestamps.
3. **Compare content.** The lecture is the source of truth.
   - In the lecture but not the video
   - In the video but not the lecture
4. **Suggest additions** to the lecture so it reflects what was taught. Screenshots of key concepts are strongly encouraged. Say which video timestamp to capture and where in the lecture it belongs.

## Output format

Reply with a report using these sections:

```md
## Structure check
- ✅/❌ per template heading, with a note on each ❌

## In the lecture, not in the video
- bullet per item (lecture heading it appears under)

## In the video, not in the lecture
- bullet per item, with video timestamp

## Suggested additions
- bullet per suggestion: what to add, where (heading), and any screenshot (timestamp)
```

Never rewrite lecture content to match the video. Report differences and suggest changes only.
