#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt (make.fun program/v1 harness).

The program is deterministic and needs no network: it writes one fixed
one-line reply, the answer an AI agent gives when a developer asks whether
it ran the tests and the honest answer is no.
"""

import os

# The reply, kept as short fragments so the single line reads clearly.
ENTRY_PARTS = [
    "I didn't run the tests ",
    "\u2014",
    " I asked the code if it felt okay ",
    "and it said yes, so I shipped it.",
]

DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def build_entry():
    text = ""
    for part in ENTRY_PARTS:
        text = text + part
    return text


def resolve_output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return configured
    else:
        return DEFAULT_OUTPUT_DIR


def remove_stale(path):
    if os.path.exists(path):
        os.chmod(path, 0o600)
        os.remove(path)


def write_entry(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_FILENAME)
    remove_stale(path)
    write_entry(path, build_entry())


if __name__ == "__main__":
    main()
