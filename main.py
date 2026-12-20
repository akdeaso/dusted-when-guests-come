#!/usr/bin/env python3
"""Emit the one-line entry for One Line From a Houseplant That Has Given Up.

The line is the plant speaking for itself. It gave up as an action, not a
confession: it stopped leaning toward the window, in a named month. The
contrast that accuses the owner is still running -- the new fern gets the
lamp and the good mornings, while this plant gets dusted only when guests
come. The program validates the line against the competition gate
(1-160 characters, one line, non-whitespace, UTF-8 encodable, plain
ASCII, no tabs or control characters) and against the two structural
rules the line is built on -- a dated surrender and a named owner --
before writing it atomically, then reads the file back and fails hard
if the bytes on disk are not exactly the validated line plus one
trailing newline.
"""

import os
import sys
import tempfile

MAX_CHARS = 160
MIN_CHARS = 1
OUTPUT_FILENAME = "entry.txt"

# The text is built from two beats: the dated surrender (the lean toward
# the window, stopped in March) and the running contrast in care (lamp
# and greetings for the new fern, dusting-for-guests for this plant).
# Keeping them as separate constants makes the structure explicit and
# lets render() validate the exact joined string that gets submitted.
SURRENDER = (
    "Marcus, I stopped leaning toward the window in March."
)
CONTRAST = (
    "The new fern gets the lamp and your good mornings; "
    "I get dusted when guests come."
)

MONTHS = (
    "January", "February", "March", "April", "May", "June", "July",
    "August", "September", "October", "November", "December",
)


def validate(text):
    """Return a list of gate violations for a candidate entry line."""
    problems = []

    if not isinstance(text, str):
        return ["entry must be a string"]

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        problems.append(
            "entry length %d outside gate %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )

    if not text.strip():
        problems.append("entry must contain non-whitespace characters")

    if text != text.strip():
        problems.append("entry must not have leading or trailing whitespace")

    if "\n" in text or "\r" in text or "\u2028" in text or "\u2029" in text:
        problems.append("entry must be a single line")

    if "\t" in text:
        problems.append("entry must not contain tab characters")

    if any(ord(char) < 0x20 or ord(char) == 0x7F for char in text):
        problems.append("entry must not contain control characters")

    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("entry must be encodable as UTF-8")

    if not text.isascii():
        problems.append("entry must contain only ASCII characters")

    if "  " in text:
        problems.append("entry must not contain double spaces")

    # Structural rules: the surrender must stay dated (a named month, so
    # giving up reads as something that already happened), and the owner
    # must stay named (the accusation has an address). A future edit
    # cannot quietly soften either.
    if not any(month in text for month in MONTHS):
        problems.append("entry must date the surrender (a named month)")

    if not text.startswith("Marcus,"):
        problems.append("entry must address the named owner")

    if not text.endswith("."):
        problems.append("entry must end with a full stop")

    return problems


def render():
    """Join the surrender and the contrast, then validate the result.

    Raises ValueError listing every gate violation, so a bad edit to
    either beat fails loudly instead of producing a silent bad entry.
    """
    line = SURRENDER + " " + CONTRAST
    problems = validate(line)
    if problems:
        raise ValueError("; ".join(problems))
    return line


def resolve_output_dir():
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return configured
    return "/output"


def write_atomically(directory, filename, content):
    """Write content via a temp file in the same directory, then rename."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, filename)

    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp creates the temp file mode 0600; make it world-readable
        # before the atomic rename so other users (the grader) can read it.
        os.chmod(temp_path, 0o644)
        os.replace(temp_path, target)
    except BaseException:
        try:
            os.unlink(temp_path)
        except OSError:
            pass
        raise

    return target


def verify_written(path, line):
    """Read the output back; raise unless it is exactly line + newline.

    Decoding is strict UTF-8 and the comparison is on the full content,
    so a truncated write, a second line, or a missing/extra trailing
    newline all fail loudly instead of passing as a valid entry.
    """
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        content = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as error:
        raise ValueError("written entry is not valid UTF-8: %s" % error)
    if content != line + "\n":
        raise ValueError(
            "written entry does not match validated line "
            "(%d bytes on disk, expected %d)"
            % (len(raw), len((line + "\n").encode("utf-8")))
        )


def main():
    try:
        line = render()
        output_dir = resolve_output_dir()
        target = write_atomically(output_dir, OUTPUT_FILENAME, line + "\n")
        verify_written(target, line)
    except ValueError as error:
        print("invalid entry: " + str(error), file=sys.stderr)
        return 1
    except OSError as error:
        print("could not write entry: " + str(error), file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
