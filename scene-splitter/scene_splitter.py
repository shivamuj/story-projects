"""Split a script text file into scenes.

A new scene starts at a heading such as:
    SCENE 1 - A VILLAGE ROAD
    INT. HOUSE - DAY
    EXT. MARKET - EVENING

Usage:
    python scene_splitter.py script.txt
"""

import re
import sys

SCENE_HEADING = re.compile(r"^(SCENE\s+\d+.*|(INT|EXT)\..*)$", re.IGNORECASE)


def split_scenes(text):
    scenes = []
    current_title = None
    current_lines = []
    for line in text.splitlines():
        if SCENE_HEADING.match(line.strip()):
            if current_title is not None:
                scenes.append((current_title, "\n".join(current_lines).strip()))
            current_title = line.strip()
            current_lines = []
        elif current_title is not None:
            current_lines.append(line)
    if current_title is not None:
        scenes.append((current_title, "\n".join(current_lines).strip()))
    return scenes


def main(argv):
    if len(argv) < 2:
        print("Usage: python scene_splitter.py script.txt")
        return
    with open(argv[1], encoding="utf-8") as script_file:
        scenes = split_scenes(script_file.read())
    print(f"Scenes found: {len(scenes)}")
    for number, (title, _body) in enumerate(scenes, start=1):
        print(f"{number}. {title}")


if __name__ == "__main__":
    main(sys.argv)
