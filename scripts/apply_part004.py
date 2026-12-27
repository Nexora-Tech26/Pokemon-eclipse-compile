#!/usr/bin/env python3
"""Pokemon Eclipse Part 004: reproducible initial Willowmere/Willow Forest edits.
Small conservative metatile changes on two existing 20x20 maps.
These maps are not yet replacements for the full future Asteria world.
"""
import argparse
import json
from pathlib import Path
import struct
import re


def modify_layout(root, layout_name, changes):
    layout_list = json.loads((root / "data/layouts/layouts.json").read_text())["layouts"]
    layout = next(it for it in layout_list if it["name"] == layout_name)
    width, height = layout["width"], layout["height"]
    path = root / layout["blockdata_filepath"]
    raw = bytearray(path.read_bytes())
    assert len(raw) == width * height * 2, f"Unexpected map size: {path}"
    edits = 0
    for x, y, tile, permitted in changes:
        assert 0 <= x < width and 0 <= y < height
        at = 2 * (y * width + x)
        old = struct.unpack_from("<H", raw, at)[0]
        if (old & 0x3FF) not in permitted:
            continue
        new = (old & ~0x3FF) | tile
        if old != new:
            struct.pack_into("<H", raw, at, new)
            edits += 1
    if edits < 12:
        raise RuntimeError(f"{layout_name} only changed {edits} tiles")
    path.write_bytes(raw)
    return edits


def main(root):
    root = root.resolve()
    assert (root / "Makefile").is_file(), root
    town_flowers = [
        (1, 4), (1, 5), (1, 6), (8, 4), (8, 5), (8, 6),
        (11, 4), (11, 5), (11, 6), (18, 4), (18, 5), (18, 6),
        (1, 11), (2, 11), (3, 11), (17, 11), (18, 11),
        (16, 12), (17, 12), (13, 14), (14, 14), (15, 14),
        (12, 17), (13, 17), (14, 17), (15, 17), (18, 12),
        (11, 15), (12, 15)
    ]
    town_changes = [(x, y, 4 if i % 4 else 3, (1,))
                    for i, (x, y) in enumerate(town_flowers)]
    town_count = modify_layout(root, "LittlerootTown_Layout", town_changes)

    meadow = [
        (6, 2), (7, 2), (12, 2), (6, 3), (7, 3), (12, 3),
        (6, 4), (7, 4), (12, 4), (5, 5), (6, 5), (12, 5),
        (7, 9), (8, 9), (9, 9), (5, 12), (6, 12),
        (9, 12), (10, 12), (8, 13), (9, 14), (10, 14),
        (11, 14), (6, 16), (7, 16), (8, 16), (9, 16),
        (6, 17), (7, 17), (8, 17), (9, 17)
    ]
    forest_changes = [(x, y, 13, (1,)) for x, y in meadow]
    forest_count = modify_layout(root, "Route101_Layout", forest_changes)

    sections_path = root / "src/data/region_map/region_map_sections.json"
    sections = json.loads(sections_path.read_text())
    matches = [it for it in sections["map_sections"]
               if it["id"] == "MAPSEC_LITTLEROOT_TOWN"]
    assert len(matches) == 1
    matches[0]["name"] = "WILLOWMERE"
    sections_path.write_text(json.dumps(sections, indent=2) + "\n")

    sign_path = root / "data/maps/LittlerootTown/scripts.inc"
    sign = sign_path.read_text()
    old = ('LittlerootTown_Text_TownSign:\n'
           '\t.string "LITTLEROOT TOWN\\n"\n'
           '\t.string "“A town that can\'t be shaded any hue.”$"')
    new = ('LittlerootTown_Text_TownSign:\n'
           '\t.string "WILLOWMERE\\n"\n'
           '\t.string "Where every journey begins.$"')
    assert old in sign, "Unable to find expected town sign dialogue"
    sign_path.write_text(sign.replace(old, new, 1))

    makefile = root / "Makefile"
    content = makefile.read_text()
    content, count = re.subn(r"^TITLE\s*\?=\s*.*$", "TITLE        ?= PKMN ECLIPSE",
                             content, count=1, flags=re.MULTILINE)
    assert count == 1
    content, count = re.subn(r"^BUILD_NAME\s*\?=\s*.*$", "BUILD_NAME   ?= eclipse",
                             content, count=1, flags=re.MULTILINE)
    assert count == 1
    makefile.write_text(content)
    print(f"Part004: Willowmere {town_count} metatiles; Willow Forest {forest_count} metatiles; game title and signs configured")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, required=True)
    args = parser.parse_args()
    main(args.root)
