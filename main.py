"""Eight Arms, Full Counter - entry for the make.fun bounty
"Eight Arms, One Ramen Pot".

The artwork is a single square illustration (entry.png, shipped in this
repository next to this script) showing a cheerful octopus chef in a
white hachimaki headband working a warm, lantern-lit ramen counter.
Every arm has its own job in the same frozen moment: one ladles broth
from the big steaming pot, one lifts a glossy bundle of noodles high
with chopsticks, one torches slices of chashu until the edges shine,
one scatters chopped scallions over a finished bowl, one reaches for
the brass service bell, one hands a steaming bowl across the counter
to a waiting customer, one keeps a folded cloth ready for wiping the
wood, and one raises a tasting spoon to check the broth. Customers
seen from behind fill the foreground stools, steam curls through the
lantern light, and the whole counter reads at a glance: one cook,
eight arms, zero idle seconds.

This script is intentionally tiny and standard-library only. It finds
entry.png beside itself via __file__ (so it works from any working
directory and never embeds the image as base64 text), then copies it
byte-for-byte to entry.png inside $MAKEFUN_OUTPUT_DIR when that
environment variable is set, falling back to /output/entry.png for
graders that use a fixed output folder. The destination directory is
created if needed. No network, no third-party packages, no surprises:
run it and the picture lands exactly where the checker expects it.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise SystemExit(f"missing artwork beside script: {source}")
    raw_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(raw_output) if raw_output else Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    size = destination.stat().st_size
    print(f"Eight Arms, Full Counter: {source.name} -> {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
