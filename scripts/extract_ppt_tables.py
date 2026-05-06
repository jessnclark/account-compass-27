import re
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def cell_text(tc):
    return "\n".join(
        "".join(t.text or "" for t in p.findall(".//a:t", NS))
        for p in tc.findall(".//a:p", NS)
    ).strip()


with zipfile.ZipFile(sys.argv[1]) as zf:
    slides = sorted(
        [n for n in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
        key=lambda n: int(re.search(r"slide(\d+)\.xml", n).group(1)),
    )
    for idx, name in enumerate(slides, 1):
        root = ET.fromstring(zf.read(name))
        tables = root.findall(".//a:tbl", NS)
        if not tables:
            continue
        print(f"\n--- SLIDE {idx} ---")
        for tbl in tables:
            for tr in tbl.findall("a:tr", NS):
                print(" | ".join(cell_text(tc) for tc in tr.findall("a:tc", NS)))
