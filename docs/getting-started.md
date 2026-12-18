# Getting started

## Prerequisites

| Requirement | Used for | Check |
|---|---|---|
| [Claude Code](https://claude.com/claude-code) | Runs the skills | `claude --version` |
| Homebrew (macOS) | Installing `ffmpeg`, `yt-dlp` | `brew --version` |
| `gh` CLI, authenticated | Cloning assignment repos | `gh auth status` |
| GitHub MCP server (optional) | Inspecting repos before cloning | `/mcp` in Claude Code |
| `claude-video` plugin | Watching lecture videos | `/plugin` |
| A Gemini API key (recommended) | Lets Gemini watch YouTube videos directly | [Google AI Studio](https://aistudio.google.com/apikey) |

## Install

### 1. Clone or open the project

Open Claude Code in the project root so it picks up `CLAUDE.md` and `.claude/skills/`.

### 2. Install the video plugin

Inside Claude Code:

```
/plugin marketplace add bradautomates/claude-video
/plugin install watch@claude-video
/reload-plugins
```

The skill is registered as `watch:watch`. Details and engine options are in [Video review setup](./video-review-setup.md).

### 3. Install local tools

```bash
brew install python ffmpeg yt-dlp
```

These are required for the local engine and for non-YouTube URLs. They are optional if you only use Gemini with YouTube links.

### 4. Configure the Gemini key

Put the key in `~/.config/watch/.env`:

```
GEMINI_API_KEY=<your key>
```

Then confirm:

```bash
python3 ~/.claude/plugins/marketplaces/claude-video/skills/watch/scripts/setup.py --engine gemini
```

Expected output: `Gemini engine is ready.` See [Video review setup](./video-review-setup.md) for where the key can live and the name it must use.

### 5. Authenticate `gh`

```bash
gh auth login
gh auth status
```

### 6. Add a module

Copy or clone a curriculum module (for example `Installfest/`) into the project root. See [Module structure](./module-structure.md) for the expected layout.

## First run

Check that the skills are discovered by typing `/` in Claude Code. You should see `review-lecture` and `structure-assignments`.

Try them:

```
/review-lecture Installfest/2-command-line-interface.md https://youtu.be/<video-id>
/structure-assignments Installfest
```

If something fails, see [Troubleshooting](./troubleshooting.md).
