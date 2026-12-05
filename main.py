#!/usr/bin/env python3
"""Write the entry poem to the output directory.

The poem is the whole deliverable: this program emits it, byte for
byte, to ``entry.txt`` inside the output directory and does nothing
else. The output directory comes from the MAKEFUN_OUTPUT_DIR
environment variable when set, and defaults to /output.

The text is kept as a list of stanzas so the shape of the poem stays
visible in the source; joining them with a blank line reproduces the
entry text exactly, with no trailing newline.
"""

import os
from pathlib import Path

STANZAS = [
    """I fixed the kitchen tap myself:
brass washer, white tape, one slow turn
past where you swore the threads would strip.
The faucet shut without a drip.""",
    """Before I thought, I opened our thread
and typed: Look, dry as bone.
You would have sent a single thumbs-up back
and asked if I had checked my tires for frost.""",
    """Just north of what I wrote,
your final line still holds November's date:
Bring the wool coat. The wind is sharp.""",
    """If I press send, my four small words
will push your voice up out of reach
and make me the last one to speak.""",
    """So I erase them, letter by slow letter,
wipe the wrench, turn off the kitchen light,
and leave you standing at the bottom
of the glass, still warning me
about the cold.""",
]

# The entry text: stanzas separated by one blank line, nothing after
# the final period.
POEM = "\n\n".join(STANZAS)

# Regular file, readable by everyone, writable only by its owner.
ENTRY_MODE = 0o644


def output_dir() -> Path:
    """Return the directory the entry file belongs in."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(target_dir: Path) -> Path:
    """Write the poem into ``target_dir`` and return the file path.

    The file is created with ENTRY_MODE directly (not left to the
    process umask) so repeated runs always produce the same result.
    """
    target_dir.mkdir(parents=True, exist_ok=True)
    entry = target_dir / "entry.txt"
    fd = os.open(entry, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, ENTRY_MODE)
    with os.fdopen(fd, "wb") as handle:
        handle.write(POEM.encode("utf-8"))
    # If the file already existed with different permissions, the
    # mode passed to os.open is ignored; normalize it explicitly.
    entry.chmod(ENTRY_MODE)
    return entry


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
