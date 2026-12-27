"""Writes the SVG files of all products. Usage: build.py FONT_DIRECTORY OUTPUT_DIRECTORY."""
import sys
from pathlib import Path

from fontTools.ttLib import TTFont

from logo import PRODUCTS, Outliner


def main(fonts, output):
    """Write one directory for each product. fonts: directory with the WOFF2 files. output: target directory."""
    name = "familjen-grotesk-latin-{}-normal.woff2"
    outliner = Outliner({weight: TTFont(Path(fonts) / name.format(weight)) for weight in (500, 700)})
    for directory, product in PRODUCTS.items():
        target = Path(output) / directory
        target.mkdir(parents=True, exist_ok=True)
        for file, svg in product(outliner).files().items():
            (target / f"{file}.svg").write_text(svg)


if __name__ == "__main__":
    main(*sys.argv[1:])
