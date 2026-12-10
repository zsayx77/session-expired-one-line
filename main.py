"""Write the one-line expired-session notice to /output/entry.txt.

Standard library only. The line is checked against the competition gate
(1-199 characters, single line) before it is written, so a bad edit fails
loudly here instead of failing the gate on the server.
"""

import os

MAX_CHARS = 199

LINE = "Your session has expired. We autosaved your work to the cloud \u2014 but the cloud's session expired too. Please log in again and do it all twice."


def build_entry():
    line = LINE.strip()
    if not line or len(line) > MAX_CHARS or "\n" in line:
        raise ValueError("entry must be one line of 1-%d characters" % MAX_CHARS)
    return line


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
