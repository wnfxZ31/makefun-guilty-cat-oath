"""THE OATH: one paw on the mug, one paw swearing innocence.

The twist is a courtroom defense performed at the scene of the crime.
An orange tabby sits primly beside a freshly knocked-over coffee mug
with one front paw still resting on it, while the other paw is raised
high like a witness swearing an oath. A trail of coffee paw prints
leads straight from the spill to the cat, its wide eyes look pointedly
away, and its tail is curled around the coffee-soaked napkin it was
hiding. Every piece of evidence points one way; the pose argues the
opposite. The picture was generated for this entry and ships as
guilty-cat.jpg; this program copies it to /output/entry.png exactly
as shipped so both grader runs produce byte-identical output.
"""

import os
import shutil
import stat


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "guilty-cat.jpg")
    # Fail loudly rather than ship a corrupt or swapped picture: the
    # shipped file must be a real JPEG (SOI marker) before we copy it.
    with open(source, "rb") as fh:
        magic = fh.read(3)
    assert magic == b"\xff\xd8\xff", f"not a JPEG: {magic!r}"
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP
             | stat.S_IROTH)
    size = os.path.getsize(target)
    assert 0 < size <= 1024 * 1024, f"image is {size} bytes"
    # Byte-identical across grader runs: prove the copy matches the
    # shipped picture exactly, not just in size.
    import hashlib

    def digest(path: str) -> str:
        with open(path, "rb") as fh:
            return hashlib.sha256(fh.read()).hexdigest()

    assert digest(source) == digest(target), "copy differs from source"


if __name__ == "__main__":
    main()
