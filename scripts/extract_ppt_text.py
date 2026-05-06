import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def shape_text(shape):
    parts = []
    for paragraph in shape.findall(".//a:p", NS):
        runs = [t.text or "" for t in paragraph.findall(".//a:t", NS)]
        if runs:
            parts.append("".join(runs))
    return "\n".join(parts).strip()


def main(path):
    with zipfile.ZipFile(path) as zf:
        slides = sorted(
            [n for n in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=lambda n: int(re.search(r"slide(\d+)\.xml", n).group(1)),
        )
        for idx, name in enumerate(slides, 1):
            root = ET.fromstring(zf.read(name))
            print(f"\n--- SLIDE {idx}: {name} ---")
            for i, sp in enumerate(root.findall(".//{http://schemas.openxmlformats.org/presentationml/2006/main}sp"), 1):
                txt = shape_text(sp)
                if txt:
                    print(f"[shape {i}] {txt}")


if __name__ == "__main__":
    main(sys.argv[1])
