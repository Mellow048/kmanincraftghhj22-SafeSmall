#!/usr/bin/env python3
"""Bright two-cup lab and a zoomed-in melt-energy comparison."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import Stage


def build_sets(proj_dir: Path = PROJ) -> None:
    out = proj_dir / "sets"

    # Scene A: the test bench. Two equal cups; the right cup visibly contains packed ice.
    a = Stage(sky="day", fog_near=30, fog_far=100)
    a.set_ground(-16, 16, -12, 14, top="light_gray_concrete", path_z=(4, 7), path_block="white_concrete")
    a.add_trees([-12, 12], z=-9, h=5)
    a.fill(-8, 0, -2, 8, 0, 2, "oak_planks")
    # Open-front glass cups, so the block interiors remain readable from the +Z camera lane.
    for x0 in (-5, 2):
        a.fill(x0, 1, -1, x0 + 2, 1, 1, "glass")
        a.fill(x0, 2, -1, x0, 3, -1, "light_blue_glass")
        a.fill(x0 + 2, 2, -1, x0 + 2, 3, -1, "light_blue_glass")
        a.fill(x0, 2, -1, x0, 3, 1, "light_blue_glass")
        a.fill(x0 + 2, 2, -1, x0 + 2, 3, 1, "light_blue_glass")
        a.fill(x0, 2, 1, x0 + 2, 3, 1, "air")
    a.fill(-4, 1, 0, -4, 2, 0, "light_blue_glass")
    a.fill(3, 1, 0, 3, 2, 0, "ice")
    a.add_lamp(-4, 1, lit=True, use_lamp=True)
    a.add_lamp(5, 1, lit=True, use_lamp=True)
    a.add_wipe_pillar(10, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-a", a.build_voxel("scene-a"), backdrop_seed=201)

    # Scene B: same experiment enlarged into a simple phase-change diagram.
    b = Stage(sky="day", fog_near=26, fog_far=84)
    b.set_ground(-15, 15, -12, 14, top="white_concrete", path_z=(4, 7), path_block="light_gray_concrete")
    b.fill(-7, 0, -3, -1, 0, 3, "cyan_terracotta")
    b.fill(1, 0, -3, 7, 0, 3, "light_blue_glass")
    # Crystal cluster: compact ice lattice beside loose water molecules (gold tokens are animated in direction).
    for x, y, z in [(-5, 1, -1), (-4, 1, -1), (-3, 1, -1), (-5, 1, 0), (-4, 1, 0), (-3, 1, 0), (-5, 1, 1), (-4, 1, 1), (-3, 1, 1)]:
        b.set(x, y, z, "ice")
    for x, y, z in [(3, 1, -1), (5, 1, 0), (3, 1, 1), (6, 1, 1)]:
        b.set(x, y, z, "light_blue_glass")
    b.fill(-6, 2, -2, -2, 2, -2, "gold_block")
    b.fill(2, 2, -2, 6, 2, -2, "gold_block")
    b.add_lamp(-4, 2, lit=True, use_lamp=True)
    b.add_lamp(4, 2, lit=True, use_lamp=True)
    b.add_wipe_pillar(-10, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-b", b.build_voxel("scene-b"), backdrop_seed=202)

    # Scene C: the same model after some crystal has melted, paired with the warming comparison cup.
    c = Stage(sky="day", fog_near=24, fog_far=78)
    c.set_ground(-15, 15, -12, 14, top="white_concrete", path_z=(4, 7), path_block="light_gray_concrete")
    c.fill(-7, 0, -3, -1, 0, 3, "cyan_terracotta")
    c.fill(1, 0, -3, 7, 0, 3, "light_blue_glass")
    for x, y, z in [(-5, 1, -1), (-4, 1, 0), (-3, 1, 1)]:
        c.set(x, y, z, "ice")
    for x, y, z in [(3, 1, -1), (5, 1, 0), (3, 1, 1), (6, 1, 1)]:
        c.set(x, y, z, "light_blue_glass")
    c.fill(-6, 2, -2, -2, 2, -2, "gold_block")
    c.fill(2, 2, -2, 6, 2, -2, "gold_block")
    c.add_lamp(-4, 2, lit=True, use_lamp=True)
    c.add_lamp(4, 2, lit=True, use_lamp=True)
    c.add_wipe_pillar(10, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-c", c.build_voxel("scene-c"), backdrop_seed=203)

    spots = {
        "left_cup": [-3.5, 0.0, 0.5],
        "right_cup": [3.5, 0.0, 0.5],
        "hero": [-1.5, 0.0, 5.4],
        "colead": [1.4, 0.0, 5.4],
        "ice_cluster": [-4.0, 1.0, 0.0],
        "water_cluster": [4.0, 1.0, 0.0],
    }
    shot_sets = {f"{i:02d}": "scene-a" for i in range(1, 7)}
    shot_sets.update({f"{i:02d}": "scene-b" for i in range(6, 11)})
    shot_sets["11"] = "scene-c"
    shot_sets.update({f"{i:02d}": "scene-a" for i in range(12, 17)})
    Stage.write_anchors(out, "scene-a", [f"{i:02d}" for i in range(1, 17)], spots, shot_sets)
    (out / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets()
