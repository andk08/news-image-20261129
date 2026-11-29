#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261129.

Copies the repository's pre-rendered entry.png into the output directory
named by MAKEFUN_OUTPUT_DIR. Standard library only, no network, and fully
deterministic: the same bytes every run. It never deletes the output
directory (or anything in it); it only writes entry.png into it.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    # Fail loudly on a partial copy instead of shipping a truncated file.
    if os.path.getsize(dest) != os.path.getsize(source):
        raise IOError("entry.png copy incomplete: size mismatch")
    # copyfile inherits the process umask, so under a restrictive umask the
    # output can land mode 0600; the grader collects /output as another
    # user, so make it world-readable before exiting.
    os.chmod(dest, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
