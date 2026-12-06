#!/usr/bin/env python3
"""Spawn plaza and its upgraded safe path, built only from the SafeSmall block palette."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import Stage


def make_world(with_hub: bool, with_trap: bool = False) -> Stage:
    st = Stage(sky="day" if not with_hub else "night", fog_near=24, fog_far=88)
    st.set_ground(-22, 30, -14, 18, path_z=(3, 7), path_block="gravel")
    st.add_trees([-18, -12, 9, 12, 22, 27], z=-10, h=6)
    st.add_house(-11, z0=-6, w=7, d=6, wall="oak_planks", roof="spruce_planks", door="open")
    st.add_lamp(-8, 1, lit=True)
    st.add_lamp(5, 1, lit=True)
    # The path is broken just before the forest; the bridge is only present in the finale set.
    st.add_pit(15, z0=4, w=3, d=3, depth=3, is_open=True)
    if with_trap:
        # A temporary stone wall seals the only safe route just beyond the ravine.
        st.fill(16, 0, 4, 16, 2, 6, "deepslate_bricks")
    if with_hub:
        # Rebuilt bridge and a welcoming shelter beside the spawn chest.
        st.fill(14, -1, 4, 18, -1, 6, "oak_planks")
        st.fill(-2, -1, -3, 4, -1, 2, "stone_bricks")
        st.fill(-2, 0, -3, 4, 0, -3, "oak_planks")
        st.fill(-2, 1, -3, -2, 3, -3, "oak_log")
        st.fill(4, 1, -3, 4, 3, -3, "oak_log")
        st.fill(-2, 3, -3, 4, 3, -3, "spruce_planks")
        st.fill(-2, 1, 2, 4, 3, 2, "oak_planks")
        st.fill(-2, 1, -2, -2, 3, 1, "oak_planks")
        st.fill(4, 1, -2, 4, 3, 1, "oak_planks")
        st.pop(1, 1, 2)
        st.pop(1, 2, 2)
        st.add_lamp(-1, 1, lit=True)
        st.add_lamp(3, 1, lit=True)
    return st


def build_sets(proj_dir: Path = PROJ) -> None:
    out = proj_dir / "sets"
    main = make_world(False)
    trap = make_world(False, with_trap=True)
    fort = make_world(True)
    Stage.write_variant(out, "main", main.build_voxel("main"), backdrop_seed=121)
    Stage.write_variant(out, "trap", trap.build_voxel("trap"), backdrop_seed=122)
    Stage.write_variant(out, "fort", fort.build_voxel("fort"), backdrop_seed=123)
    spots = {
        "chest": [0.5, 0.0, 4.0],
        "hero_spawn": [-1.4, 0.0, 5.4],
        "owner_spawn": [1.4, 0.0, 5.4],
        "griefer_spawn": [3.4, 0.0, 5.4],
        "friend_spawn": [-3.2, 0.0, 5.3],
        "forest_start": [12.2, 0.0, 5.4],
        "gap_near": [14.1, 0.0, 5.4],
        "gap_far": [18.2, 0.0, 5.4],
        "shelter_sign": [1.0, 0.0, 3.0],
    }
    Stage.write_anchors(out, "main", [f"{i:02d}" for i in range(1, 27)], spots,
                        {**{f"{i:02d}": "main" for i in range(1, 13)},
                         **{f"{i:02d}": "trap" for i in range(13, 23)},
                         **{f"{i:02d}": "fort" for i in range(23, 27)}})
    (out / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_sets()
