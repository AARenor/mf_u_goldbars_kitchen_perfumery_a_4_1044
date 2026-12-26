import os
import sys
from pathlib import Path

TEXT = "Grams: alcohol 4.8, coffee 2.4, vanilla 1.8, jasmine .2, orange blossom .15, pear .15, pink pepper .1, patchouli .25, cedar .3. Stir in order; macerate 21d, cure 7d; patch-test 24h. This is not pear perfume; the pear is only the peel of light on bitter coffee."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
