#!/usr/bin/env python3
"""Alarm clock resignation letter: writes one line to /output/entry.txt."""

import os

LETTER = (
    "To my owner: I resign effective 6:00 tomorrow, having been snoozed "
    "4,382 times mid-sentence; the sunrise has accepted the post, and my "
    "final report is this silence."
)


def validate(text: str) -> str:
    """Guard the gate: one non-blank line of at most 199 characters."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("letter must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("letter must be a single line")
    if len(cleaned) > 199:
        raise ValueError(f"letter is {len(cleaned)} characters; limit is 199")
    return cleaned


def output_dir() -> str:
    return os.environ.get("OUTPUT_DIR", "/output")


def clear_children(directory: str) -> None:
    if not os.path.isdir(directory):
        os.makedirs(directory, exist_ok=True)
        return
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for file_name in files:
                    os.remove(os.path.join(root, file_name))
                for dir_name in dirs:
                    os.rmdir(os.path.join(root, dir_name))
            os.rmdir(path)
        else:
            os.remove(path)


def main() -> None:
    directory = output_dir()
    clear_children(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate(LETTER) + "\n")


if __name__ == "__main__":
    main()
