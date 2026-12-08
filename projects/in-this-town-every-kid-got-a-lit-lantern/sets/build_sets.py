#!/usr/bin/env python3
"""Original sets for `in-this-town-every-kid-got-a-lit-lantern` (SafeSmall Stage builders).

One continuous town geography built twice (dusk + night variants):
  west lane  (x -18..0)   lantern-lighting lane, bakery stall, houses
  gate       (x 2..11)    clock tower, stone gate gap where the golem fights
  woods      (x 12..24)   dark trees, hollow-tree shelter hut at the east end
Buildings z <= -2, path z = 3..6, camera corridor z >= 8 stays clear.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import Stage  # noqa: E402


def _build_town(sets_dir: Path, set_id: str, sky: str, seed: int) -> dict:
    st = Stage(sky=sky, fog_near=24 if sky == "night" else 28, fog_far=72 if sky == "night" else 96)
    st.set_ground(x0=-20, x1=26, z0=-12, z1=14, top="grass_block", path_z=(3, 6), path_block="stone_bricks")
    st.add_trees([-17, -12, -7, -2, 14, 18, 22], z=-9, h=5)
    st.add_trees([13, 17, 21], z=-6, h=5)
    h1 = st.add_house(-16, z0=-4, w=7, d=5, wall="oak_planks", roof="spruce_planks", door="open")
    h2 = st.add_house(-9, z0=-4, w=6, d=5, wall="white_concrete", roof="oak_planks", door="open")
    ct = st.add_clock_tower(3, z0=-4, h=10)
    # Cleric cottage east of the gate.
    st.add_house(12, z0=-4, w=6, d=5, wall="bricks", roof="spruce_planks", door="open")
    # Bakery stall on the lane (counter, posts, roof) where the kid begs for clay.
    st.fill(-13, 0, 1, -10, 0, 1, "oak_planks")
    st.set(-12, 1, 1, "hay_block")
    st.set(-11, 1, 1, "barrel")
    st.set(-13, 0, 0, "oak_log"); st.set(-13, 1, 0, "oak_log"); st.set(-13, 2, 0, "oak_log")
    st.set(-10, 0, 0, "oak_log"); st.set(-10, 1, 0, "oak_log"); st.set(-10, 2, 0, "oak_log")
    st.fill(-14, 3, 0, -9, 3, 1, "spruce_planks")
    # Gate: two stone wall stubs with a lantern-lit gap the golem defends.
    st.fill(6, 0, -2, 7, 3, -2, "stone_bricks")
    st.fill(11, 0, -2, 12, 3, -2, "stone_bricks")
    st.set(8, 0, -2, "oak_log"); st.set(8, 1, -2, "oak_log"); st.set(8, 2, -2, "oak_log"); st.set(8, 3, -2, "lantern")
    st.set(10, 0, -2, "oak_log"); st.set(10, 1, -2, "oak_log"); st.set(10, 2, -2, "oak_log"); st.set(10, 3, -2, "lantern")
    # Hollow-tree shelter hut at the woods' east end.
    hut = st.add_house(19, z0=-3, w=5, d=4, wall="dark_oak_planks", roof="spruce_planks", door="open")
    for lx in (-14, -8, -2, 4, 9, 14):
        st.add_lamp(lx, 2, lit=True)
    Stage.write_variant(sets_dir, set_id, st.build_voxel(set_id), backdrop_seed=seed)
    return {"bell_at": ct["bell_at"], "hut_door": hut["door_at"], "hut_front": hut["front"],
            "doors": [h1["door_at"], h2["door_at"]]}


def main() -> None:
    sets_dir = PROJ / "sets"
    sets_dir.mkdir(parents=True, exist_ok=True)
    meta_d = _build_town(sets_dir, "town-dusk", sky="sunset", seed=51)
    _build_town(sets_dir, "town-night", sky="night", seed=52)
    shot_sets = {
        **{f"{i:02d}": "town-dusk" for i in range(1, 11)},
        **{f"{i:02d}": "town-night" for i in range(11, 24)},
        **{f"{i:02d}": "town-dusk" for i in range(24, 31)},
    }
    Stage.write_anchors(
        sets_dir, "town-dusk", [f"{i:02d}" for i in range(1, 31)],
        {"kid": [-4.0, 0.0, 4.5], "golem": [-7.0, 0.0, 4.2], "vkid1": [-2.0, 0.0, 4.3], "vkid2": [0.5, 0.0, 4.4]},
        shot_sets=shot_sets,
    )
    spots = {
        "bell_at": meta_d["bell_at"],
        "hut_door": meta_d["hut_door"],
        "hut_front": meta_d["hut_front"],
        "stall_at": [-11.5, 0.0, 2.2],
        "gate_at": [9.0, 0.0, 3.5],
    }
    (sets_dir / "spots.json").write_text(json.dumps(spots, indent=2) + "\n", encoding="utf-8")
    print("built town-dusk + town-night + spots.json")


if __name__ == "__main__":
    main()
