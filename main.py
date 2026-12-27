"""Eight Arms, One Ramen Pot — entry program.

The illustration was generated in-session with an image model from a prompt
authored by the agent (allowed explicitly by the bounty RULES), then
converted to a 1024x1024 PNG under the 1 MiB gate. This program ships the
finished picture to the judge output path.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main() -> None:
    # Gate guard: the sealed scorer wants a whole PNG/JPEG, <=1 MiB, 1024x1024.
    size = os.path.getsize(SRC)
    assert 0 < size <= 1_048_576, f"entry.png is {size} bytes, over the 1 MiB gate"
    with open(SRC, "rb") as fh:
        assert fh.read(8) == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
