#!/usr/bin/env python3
"""Original sets for `in-this-town-every-lie-grows-a-flower` (SafeSmall, built with Stage).

Three zones on the +Z corridor convention (buildings z <= -2, path z = 3..6, camera z >= 8):
  square         day square with clock tower, bakery house, well, and flower beds that
                 materialize by waves in the anim builder; `square-wilted` is the same
                 square after the confession (flowers gone, grass only).
  bakery         bakery porch where the basket fell and the lie was told.
  nightpath      lantern night path home where more flowers grow along the walk.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402

# Flower bed cells in the square (used by anim waves + spots.json).
FLOWER_CELLS = (
    [(x, 1) for x in range(-12, 13, 2)]
    + [(x, 2) for x in range(-11, 12, 2)]
    + [(x, 6) for x in range(-10, 11, 3)]
)


def _flower_beds(st: Stage, grown: bool) -> None:
    for i, (fx, fz) in enumerate(FLOWER_CELLS):
        if not grown:
            st.set(fx, 0, fz, "short_grass")
        elif i % 3 == 0:
            st.set(fx, 0, fz, "poppy")
        elif i % 3 == 1:
            st.set(fx, 0, fz, "dandelion")
        else:
            st.set(fx, 0, fz, "short_grass")


def _build_square(sets_dir: Path, set_id: str, grown: bool) -> dict:
    st = Stage(sky="day", fog_near=26, fog_far=92)
    st.set_ground(x0=-18, x1=18, z0=-12, z1=14, top="grass_block", path_z=(3, 6), path_block="stone_bricks")
    st.add_trees([-16, -9, 15], z=-9, h=5)
    h1 = st.add_house(-14, z0=-4, w=7, d=5, wall="bricks", roof="spruce_planks", door="open")
    h2 = st.add_house(-6, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    ct = st.add_clock_tower(1, z0=-4, h=10)
    bak = st.add_house(9, z0=-4, w=7, d=5, wall="bricks", roof="oak_planks", door="open")
    for lx in (-11, -3, 6, 13):
        st.add_lamp(lx, 2, lit=True)
    # Well basin on the east edge (water plane y=-1 in a stone deck, posts at back only).
    for x in range(14, 18):
        for z in range(0, 4):
            st.set(x, -3, z, "cobblestone")
            st.set(x, -2, z, "air")
            st.set(x, -1, z, "water" if x in (15, 16) and z in (1, 2) else "stone_bricks")
    for wx in (14, 17):
        st.set(wx, 0, 0, "oak_log")
        st.set(wx, 1, 0, "lantern")
    _flower_beds(st, grown)
    # Bakery stall in the square (counter + posts + roof) where the basket fell.
    st.fill(3, 0, 1, 6, 0, 1, "oak_planks")
    st.set(4, 1, 1, "hay_block")
    st.set(5, 1, 1, "barrel")
    st.set(3, 0, 0, "oak_log"); st.set(3, 1, 0, "oak_log"); st.set(3, 2, 0, "oak_log")
    st.set(6, 0, 0, "oak_log"); st.set(6, 1, 0, "oak_log"); st.set(6, 2, 0, "oak_log")
    st.fill(2, 3, 0, 7, 3, 1, "spruce_planks")
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=63)
    return {"bell_at": ct["bell_at"], "bak_door": bak["door_at"], "clock_at": ct["clock_at"], "doors": [h1["door_at"], h2["door_at"], bak["door_at"]]}


def _build_bakery(sets_dir: Path) -> dict:
    st = Stage(sky="day", fog_near=24, fog_far=84)
    st.set_ground(x0=-14, x1=16, z0=-10, z1=12, top="grass_block", path_z=(2, 6), path_block="dirt_path")
    st.add_trees([-11, 12], z=-8, h=5)
    bak = st.add_house(-6, z0=-4, w=11, d=6, wall="bricks", roof="spruce_planks", door="open")
    porch = st.add_porch(1, z0=-2, w=6, wall="spruce_planks")
    # Stall counter with bread at the front, basket spot on the path in front of it.
    st.fill(3, 0, 1, 6, 0, 1, "oak_planks")
    st.set(4, 1, 1, "hay_block")
    st.set(5, 1, 1, "barrel")
    st.add_lamp(-3, 1, lit=True)
    st.add_lamp(8, 1, lit=True)
    Stage.write_variant(sets_dir, "bakery", st.build_voxel("bakery"), backdrop_seed=41)
    return {"bak_door": bak["door_at"], "porch_seat": porch["seat"], "porch_center": porch["center"]}


def _build_nightpath(sets_dir: Path) -> None:
    st = Stage(sky="night", fog_near=18, fog_far=68)
    st.set_ground(x0=-16, x1=16, z0=-10, z1=12, top="grass_block", path_z=(3, 6), path_block="cobblestone")
    st.add_trees([-12, -6, 4, 11], z=-8, h=5)
    st.add_house(-11, z0=-4, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_house(7, z0=-4, w=6, d=5, wall="white_concrete", roof="oak_planks", door="open")
    for lx in (-8, 0, 8):
        st.add_lamp(lx, 2, lit=True)
    for i, fx in enumerate(range(-12, 13, 2)):
        st.set(fx, 0, 2, "poppy" if i % 2 == 0 else "dandelion")
    Stage.write_variant(sets_dir, "nightpath", st.build_voxel("nightpath"), backdrop_seed=77)


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    meta = _build_square(sets_dir, "square", grown=True)
    _build_square(sets_dir, "square-wilted", grown=False)
    _build_nightpath(sets_dir)

    shot_sets = {
        **{f"{i:02d}": "square" for i in (1, 2, 12, 13, 14, 17, 18, 19, 20)},
        **{f"{i:02d}": "square" for i in range(3, 10)},
        **{f"{i:02d}": "nightpath" for i in (10, 11)},
        **{f"{i:02d}": "square" for i in (15, 16)},
        **{f"{i:02d}": "square-wilted" for i in range(21, 25)},
    }
    Stage.write_anchors(
        sets_dir, "square", [f"{i:02d}" for i in range(1, 25)],
        {"girl": [0.0, 0.0, 4.5], "hero": [1.8, 0.0, 4.2], "rival": [-2.0, 0.0, 4.2], "elder1": [3.2, 0.0, 3.4]},
        shot_sets=shot_sets,
    )
    spots = {
        "bell_at": meta["bell_at"],
        "bak_door": meta["bak_door"],
        "porch_seat": [4.5, 0.0, 2.5],
        "porch_center": [4.5, 0.0, 3.0],
        "flower_cells": [[x, 0, z] for (x, z) in FLOWER_CELLS],
        "festival_at": [6.0, 0.0, 2.0],
        "square_doors": meta["doors"],
        "basket_at": [3.5, 0.0, 3.5],
        "elder_square": [3.2, 0.0, 3.4],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built square (+wilted), bakery, nightpath + spots.json")


if __name__ == "__main__":
    main()
