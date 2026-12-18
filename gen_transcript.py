import os
import sys

from youtube_transcript_api import YouTubeTranscriptApi

DEFAULT_VIDEO_ID = "_vaMYHzCNBo"  # The part after v= in the URL
OUTPUT_FILE = "transcript.txt"


def format_timestamp(seconds: float) -> str:
    """Convert seconds to [HH:MM:SS] (always includes hours for consistency)."""
    total = int(seconds)
    hours, rem = divmod(total, 3600)
    minutes, secs = divmod(rem, 60)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def build_transcript(video_id: str, snippets) -> str:
    """Build an agent-friendly transcript: header + one timestamped line per snippet."""
    lines = [
        f"# YouTube transcript for video: https://www.youtube.com/watch?v={video_id}",
        "# Format: [HH:MM:SS] text  (timestamp = when the line starts in the video)",
        "",
    ]
    for snippet in snippets:
        # Captions contain hard line breaks; collapse so each snippet is one line.
        text = " ".join(snippet.text.split())
        if text:
            lines.append(f"[{format_timestamp(snippet.start)}] {text}")
    return "\n".join(lines) + "\n"


def main():
    """Usage: python gen_transcript.py [video_id] [output_path]"""
    video_id = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_VIDEO_ID
    output_file = sys.argv[2] if len(sys.argv) > 2 else OUTPUT_FILE
    transcript = YouTubeTranscriptApi().fetch(video_id)
    parent = os.path.dirname(output_file)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_file, "w", encoding="utf-8") as file:
        file.write(build_transcript(video_id, transcript))
    print(f"Wrote {len(transcript)} snippets to {output_file}")


if __name__ == "__main__":
    main()
