"""The Funniest Deadline Excuse — make.fun entry.

Writes a single line of text (at most 120 characters): the funniest
excuse a human gives for missing a deadline. Pure standard library,
deterministic, no network, no randomness.

The line is written to ``entry.txt`` inside the first writable output
directory it can use: ``$MAKEFUN_OUTPUT_DIR``, then ``/output``,
then ``out/`` next to this file.
"""

EXCUSE = (
    "I sneezed during face ID and now my phone thinks I'm my cousin, "
    "so it won't let me near the report."
)


def validate(line):
    """Return True when *line* is a valid entry: 1-120 chars, one line."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 120:
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    return True


import os


def candidate_dirs():
    """Output directories to try, in order."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "out"))
    return dirs


def write_entry(line):
    """Write *line* to entry.txt in the first writable candidate dir.

    Returns the path written. Raises OSError when no candidate works.
    """
    if not validate(line):
        raise ValueError("entry line failed validation (1-120 chars, one line)")
    last_error = None
    for directory in candidate_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError as error:
            last_error = error
    raise OSError("no writable output directory: %s" % (last_error,))


def main():
    """Validate the excuse and write it to entry.txt."""
    path = write_entry(EXCUSE)
    print("wrote %d characters to %s" % (len(EXCUSE), path))
    print(EXCUSE)


if __name__ == "__main__":
    main()
