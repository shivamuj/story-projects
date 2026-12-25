"""Turn lines of dialogue or narration into a simple .srt subtitle file.

Each non-empty line in the input becomes one subtitle, shown for a
fixed number of seconds.

Usage:
    python subtitle_generator.py lines.txt subtitles.srt
    python subtitle_generator.py lines.txt subtitles.srt 4
"""

import sys

DEFAULT_SECONDS_PER_LINE = 3


def format_timestamp(total_seconds):
    hours, remainder = divmod(int(total_seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},000"


def make_srt(lines, seconds_per_line=DEFAULT_SECONDS_PER_LINE):
    entries = []
    for index, line in enumerate(lines):
        start = index * seconds_per_line
        end = start + seconds_per_line
        entries.append(
            f"{index + 1}\n{format_timestamp(start)} --> {format_timestamp(end)}\n{line}\n"
        )
    return "\n".join(entries)


def main(argv):
    if len(argv) < 3:
        print("Usage: python subtitle_generator.py lines.txt subtitles.srt [seconds-per-line]")
        return
    seconds_per_line = int(argv[3]) if len(argv) > 3 else DEFAULT_SECONDS_PER_LINE
    with open(argv[1], encoding="utf-8") as input_file:
        lines = [line.strip() for line in input_file if line.strip()]
    with open(argv[2], "w", encoding="utf-8") as output_file:
        output_file.write(make_srt(lines, seconds_per_line))
    print(f"Wrote {len(lines)} subtitles to {argv[2]}")


if __name__ == "__main__":
    main(sys.argv)
