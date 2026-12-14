"""Alarm clock excuse entry: writes one line to the output file."""

import os

LINE = (
    "I rang at 7:00, you threw me into the laundry hamper, so I've been "
    "beeping into your gym socks for an hour \u2014 I'm not broken, "
    "I'm trapped on duty."
)


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    paths.append(os.path.join(here, "entry.txt"))
    return paths


def main():
    # Gate is 1-200 characters; keep the line honest before writing it.
    assert 1 <= len(LINE) <= 200
    seen = set()
    for path in candidate_paths():
        if path in seen:
            continue
        seen.add(path)
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
