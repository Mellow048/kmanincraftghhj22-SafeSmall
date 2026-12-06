#!/usr/bin/env python3
"""Three isolated, lantern-lit story sets for the goodbye-door folktale."""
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

    # A: family bakery courtyard — warm, close, and safe before the rule bites.
    a = Stage(sky="night", fog_near=24, fog_far=82)
    a.set_ground(-15, 15, -12, 15, path_z=(3, 7), path_block="stone_bricks")
    a.add_trees([-11, 10], z=-9, h=5)
    home = a.add_house(-7, z0=-5, w=7, d=6, wall="bricks", roof="spruce_planks", door="open")
    a.add_porch(1, z0=-2, w=5, wall="spruce_planks")
    a.add_lamp(-5, 1, lit=True)
    a.add_lamp(3, 1, lit=True)
    a.add_wipe_pillar(8, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-a", a.build_voxel("scene-a"), backdrop_seed=81)

    # B: the town gate — sealed stone, wet road, and a choice visible in one frame.
    b = Stage(sky="night", fog_near=19, fog_far=70)
    b.set_ground(-16, 16, -12, 16, path_z=(3, 7), path_block="cobblestone")
    b.add_trees([-12, 12], z=-9, h=6)
    # The sealed family doorway is a separate stone facade on the left side of the set.
    b.fill(-7, 0, -2, -1, 3, -2, "deepslate_bricks")
    b.fill(-6, 4, -2, -2, 4, -2, "deepslate_bricks")
    # The old town gate sits farther right; its open center frames the ridge road.
    b.fill(7, 0, -5, 9, 4, -4, "deepslate_bricks")
    b.fill(13, 0, -5, 15, 4, -4, "deepslate_bricks")
    b.fill(9, 3, -5, 13, 4, -4, "deepslate_bricks")
    b.add_lamp(-6, 1, lit=True)
    b.add_lamp(8, 1, lit=True)
    b.add_lamp(14, 1, lit=True)
    b.add_wipe_pillar(-9, 2, h=6, block="oak_log")
    b.add_wipe_pillar(16, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-b", b.build_voxel("scene-b"), backdrop_seed=82)

    # C: a healer's porch across the ridge, paired with the sealed home wall/window.
    c = Stage(sky="night", fog_near=18, fog_far=64)
    c.set_ground(-18, 18, -12, 16, path_z=(3, 7), path_block="gravel")
    c.add_trees([-14, 13], z=-9, h=6)
    healer = c.add_house(-9, z0=-5, w=6, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    c.add_lamp(-6, 1, lit=True)
    # A separate stone facade: the old door is gone, but the sister has cut a tiny window.
    c.fill(3, 0, 2, 9, 3, 2, "deepslate_bricks")
    c.fill(5, 1, 2, 6, 2, 2, "air")
    c.fill(5, 1, 2, 6, 2, 2, "glass")
    c.set(4, 2, 2, "lantern")
    c.set(7, 2, 2, "lantern")
    c.add_wipe_pillar(-12, 2, h=6, block="oak_log")
    c.add_wipe_pillar(11, 2, h=6, block="oak_log")
    Stage.write_variant(out, "scene-c", c.build_voxel("scene-c"), backdrop_seed=83)

    spots = {
        "home_door": home["door_at"],
        "home_front": home["front"],
        "home_inside": home["inside"],
        "bakery_seat": [3.5, 0.0, 1.6],
        "gate_center": [0.0, 0.0, 5.0],
        "healer_door": healer["door_at"],
        "healer_front": healer["front"],
        "home_window": [5.5, 1.2, 2.5],
        "ridge_hero": [-3.0, 0.0, 5.0],
        "ridge_girl": [6.3, 0.0, 5.0],
        "ridge_mom": [7.7, 0.0, 5.0],
    }
    shot_sets = {f"{i:02d}": "scene-a" for i in range(1, 7)}
    shot_sets.update({f"{i:02d}": "scene-b" for i in range(7, 16)})
    shot_sets.update({f"{i:02d}": "scene-c" for i in range(16, 24)})
    shot_sets["24"] = "scene-a"
    Stage.write_anchors(out, "scene-a", [f"{i:02d}" for i in range(1, 25)], spots, shot_sets)
    (out / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets()
