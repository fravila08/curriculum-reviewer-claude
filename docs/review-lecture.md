# review-lecture

Compares a written lecture to the recording of it being delivered and reports the differences. The lecture is always the source of truth. The skill is review-only: it does not edit the lecture unless you ask afterwards.

Skill file: [`.claude/skills/review-lecture/SKILL.md`](../.claude/skills/review-lecture/SKILL.md)

## Usage

```
/review-lecture <lecture-path> <youtube-url>
```

Example:

```
/review-lecture Installfest/2-command-line-interface.md https://youtu.be/V-U1vrL1FIE
```

If either argument is missing or the file does not exist, the skill asks before continuing. It may also run automatically when you ask Claude to review or compare a lecture with its video.

## Requirements

- The `watch:watch` skill from the `claude-video` plugin. See [Video review setup](./video-review-setup.md). If it is unavailable, the skill stops and offers to continue from a transcript you supply. It does not guess at the video's contents.

## Steps

1. **Structure check.** Compare the lecture's headings to the standard template.
2. **Watch the video** with `watch:watch`, noting topics, demos, commands and concepts with timestamps.
3. **Compare content.** What is in the lecture but not the video, and the reverse.
4. **Suggest additions** so the lecture reflects what was taught, including screenshots of key concepts.

## The lecture template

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

Topics and sub-topics vary in number and name. Every heading except `External Resources` is required, in this order, and the Assignments link must be last. See [Module structure](./module-structure.md).

## Report format

```md
## Structure check
- ✅/❌ per template heading, with a note on each ❌

## In the lecture, not in the video
## In the video, not in the lecture      (with video timestamps)
## Suggested additions                  (what, where, and any screenshot timestamp)
```

## Caveats

- With the Gemini engine the video analysis is Gemini's account of the video, not frames the skill viewed itself. Timestamps are approximate. Confirm anything surprising before acting on it.
- A brief mention in the video can be missed by the outline, so items listed under "in the lecture, not in the video" should be confirmed.
- Long videos (over about 10 minutes) are covered less densely by the local engine. See [Video review setup](./video-review-setup.md#local-engine).
