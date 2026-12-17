"""Sofa Fluff Denial: one original picture of proud innocent denial.

A golden retriever sits upright amid the exploded sofa cushion,
fluff perched on its head like a wig, pretending nothing happened.
The program writes that picture to /output/entry.png.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if os.path.isdir("/output"):
        dest = "/output/entry.png"
    else:
        dest = os.path.join(here, "entry.png")
    # The gate takes at most 1 MiB; the shipped picture is ~326 KB.
    assert os.path.getsize(source) <= 1024 * 1024
    shutil.copyfile(source, dest)


if __name__ == "__main__":
    main()
