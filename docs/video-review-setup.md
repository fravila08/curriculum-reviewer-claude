# Video review setup

`review-lecture` relies on the `watch:watch` skill from the [`claude-video`](https://github.com/bradautomates/claude-video) plugin to see what was taught in a lecture video.

## Install

```
/plugin marketplace add bradautomates/claude-video
/plugin install watch@claude-video
/reload-plugins
```

## Choosing an engine

| Engine | How it works | Needs | Privacy |
|---|---|---|---|
| `gemini` (default here) | Google's Gemini model watches the whole video, including audio, and returns a timestamped answer | `GEMINI_API_KEY` | The video URL (or uploaded file) goes to Google |
| `local` | `yt-dlp` downloads the video, `ffmpeg` extracts frames, and captions supply the transcript | `ffmpeg`, `yt-dlp` | Nothing goes to Google |

The watch skill never switches engines on its own. If Gemini fails, it reports the error and asks before rerunning with `--engine local`. Use `local` for private videos or anything that must not leave your machine.

## The Gemini API key

The skill looks for `GEMINI_API_KEY` in this order:

1. An exported environment variable
2. `~/.config/watch/.env` (recommended)
3. A `.env` in the directory Claude Code was started from

Notes:

- The variable must be named `GEMINI_API_KEY`. The `.env.example` in this repo uses a different name (`GEMINI_KEY`), which the watch skill does not read.
- Keep the key out of the project folder when possible so it cannot be committed by accident.
- Confirm configuration without printing the key:

  ```bash
  python3 ~/.claude/plugins/marketplaces/claude-video/skills/watch/scripts/setup.py --engine gemini
  ```

## Models

The default Gemini model is `gemini-3.7-flash`. When it is overloaded (HTTP 503), override the model for a run:

```bash
WATCH_GEMINI_MODEL=gemini-3.6-flash python3 <path>/watch.py "<url>" --engine gemini --question "..."
```

To change it permanently, add `WATCH_GEMINI_MODEL=<model>` to `~/.config/watch/.env`. Other tunables: `WATCH_GEMINI_TIMEOUT` (seconds, default 600).

## Local engine

```bash
brew install python ffmpeg yt-dlp
```

Run with `--engine local`. Captions are used first. For videos without usable captions you can enable a speech fallback (WhisperX locally, or Groq/OpenAI in the cloud) through the skill's setup wizard. WhisperX needs a one-time download of about 1.5 GB, 3 GB free disk, and 8 GB RAM.

For videos longer than about 10 minutes, local frame coverage is sparse. Use `--start` / `--end` to zoom into a section, or `--detail token-burner` for every scene change.

## What gets sent where

- Gemini engine: YouTube URLs are sent to Google. Local files are uploaded to Google's Files API and deleted after the answer.
- Local engine: contacts only the video host (through `yt-dlp`). Nothing is sent to Google.
- Keys are sent only as request headers and are never printed by the skill.
