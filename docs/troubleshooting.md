# Troubleshooting

## Skills do not appear after typing `/`

- The folder must be lowercase `.claude/skills/<name>/SKILL.md`, not `.claude/SKILLS/`.
- The file needs YAML frontmatter with `name` and `description`.
- Run `/reload-plugins` or restart Claude Code.

## Gemini returns HTTP 503 ("high demand")

The default model `gemini-3.7-flash` can be overloaded. Retry in a few minutes, or use another model for the run:

```bash
WATCH_GEMINI_MODEL=gemini-3.6-flash python3 <path>/watch.py "<url>" --engine gemini --question "..."
```

Set `WATCH_GEMINI_MODEL` in `~/.config/watch/.env` to make it permanent. The watch skill does not fall back to the local engine automatically.

## Gemini says the key is missing, or the new key is ignored

- The variable must be `GEMINI_API_KEY`. The repo's `.env.example` uses `GEMINI_KEY`, which watch does not read.
- Lookup order is: exported variable, then `~/.config/watch/.env`, then `.env` in the directory where Claude Code started. An old key in an earlier location overrides a newer one in a later location.
- Confirm with `python3 ~/.claude/plugins/marketplaces/claude-video/skills/watch/scripts/setup.py --engine gemini`.
- To test a key directly, a short script using the `google-genai` package works (it reads `GEMINI_API_KEY` from the environment).

## Local engine returns Arabic (or other wrong-language) captions

YouTube sometimes only exposes an auto-generated caption track in an unexpected language. The transcript is then not reliable evidence. Options:

- Try `--sub-lang en` once YouTube stops rate limiting you.
- Use the Gemini engine.
- Enable local speech transcription (WhisperX). See [Video review setup](./video-review-setup.md#local-engine).

## HTTP 429 "Too Many Requests" from YouTube

`yt-dlp` was rate limited. Wait several minutes before retrying. Repeated attempts make it worse. Keep `yt-dlp` current with `brew upgrade yt-dlp`.

## `ffmpeg` or `yt-dlp` not found

```bash
brew install python ffmpeg yt-dlp
```

Then reopen the terminal and restart Claude Code so they are on the path.

## `gh repo clone` fails

- Check `gh auth status`; run `gh auth login` if needed.
- Private repos need access through your GitHub account.
- If `gh` is unavailable the `structure-assignments` skill stops and asks rather than guessing.

## The module folder is missing

Module folders such as `Installfest/` are copied in when needed and may be absent. Add the folder to the project root, or pass the full path to the skill.
