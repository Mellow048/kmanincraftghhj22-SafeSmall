# SafeSmall Python & FX Cheatsheet

Import in `sets/build_sets.py` and `anim/build_autokey.py`:
```python
from safecraft import Stage, ShotBuilder
```

## 1. `Stage` API (`sets/build_sets.py`)

World coordinate convention: **+X = right**, **+Y = up**, **+Z = toward camera**.
Facing yaw: **`0` = +Z (camera)**, **`-90` = +X (right)**, **`+90` = -X (left)**, **`180` = -Z (away)**.
Keep scenery `z <= 3`, walk corridor `z = 4..7`, camera free `z >= 8`, and two-shot partners within `1.6..2.2m` of each other!

- `st = Stage(sky="day"|"night", fog_near=26, fog_far=92)`
- `st.set_ground(x0=-48, x1=112, z0=-12, z1=24, top="grass_block", path_z=(4, 7), path_block="stone_bricks")`
- `st.add_house(x0, z0=-3, w=6, d=5, wall="bricks", roof="spruce_planks", door="open"|True)` -> `{"door_at", "front", "inside"}` (`door="open"` leaves doorway empty for animated `raw.doors`)
- `st.add_porch(x0, z0=0, w=5, wall="spruce_planks")` -> `{"seat", "center"}`
- `st.add_clock_tower(x0, z0=-3, h=11)` -> `{"clock_at", "bell_at", "square"}`
- `st.add_pit(x0, z0=4, w=3, d=3, depth=4, is_open=False)` -> `{"cells", "box", "north_rim", "west_rim", "center", "bottom"}`
- `st.add_classroom(x0, z0=-1)` -> `{"front_seat", "back_seat"}`
- `st.add_void_chamber(cx=94, w=24, with_bench=True)` -> `{"center", "left_seat", "right_seat"}`
- `st.add_trees(xs, z=-9, h=5)`, `st.add_lamp(x, z=2, lit=True, use_lamp=False)`
- `st.set(x, y, z, blk)`, `st.fill(x0,y0,z0,x1,y1,z1, blk)`, `st.pop(x,y,z)`
- `Stage.write_variant(sets_dir, "main", st.build_voxel("main"))`
- `Stage.write_anchors(sets_dir, "main", shot_ids, spots_dict, shot_sets={...})`

## 2. `ShotBuilder` API (`anim/build_autokey.py`)

- `sb = ShotBuilder(topic="in-this-town"|"explainer"|"server-lore")`
- `sb.add_shot(sid, *, set_name="main", subject="hero"|"two:a,b"|"face:hero", shot="wide"|"two_shot"|"medium"|"face_closeup", figs={...}, acts={...}, raw={...}, shake=[[f, amp]], cut=False)`
- `ShotBuilder.floor_crack(x0, z0, x1, z1, f=12, color="#ff4040")` -> returns `(blockfx, outlines)` tuple.
- `sb.write(proj_dir)` -> writes `anim/autokey.json`, syncs `anim/project.json` `sections`, updates `anim/shots.json`.

**What `ShotBuilder` auto-fixes for you:**
1. Locks camera `facing: 0` when actors face north (`abs(facing) > 82`).
2. Adds `exit:<id>@0-12` when panning `>= 2.5m` between shots.
3. Adds `airborne:<id>@0-end` when a walk changes Y `> 0.4m`.
4. Lowers `soulFlames` (`offset: [0, 0.68, 0.24]`) and `tethers` (`yOffset: 0.68`) when an actor performs `sit` / `fallBack`.

## 3. Valid `acts`, FX, Skins, and Audio

- **Acting `kind`**: `talk`, `wave`, `point`, `crouch`, `sit`, `fallBack`, `shrug`, `nod`, `headShake`, `headDrop`, `doubleTake`, `reach`, `punch`, `place`, `thumbsUp`, `armsUp`, `present`, `badge` (`badge: "?"|"!"`), `expr` (`expr: "grin"|"joy"|"laugh"|"sad"|"cry"|"shock"|"nervous"|"confused"|"angry"|"relief"|"aha"`).
- **FX inside `raw`**: `doors`, `signs`, `items`, `waves`, `blockfx`, `outlines`, `cracks` (vertical walls only: `face` + `from`), `soulFlames`, `tethers`, `wallClocks`, `chatHud`, `fallingBlocks`, `bursts`, `tags`.
- **Wide skins (`wide/<name>`)**: `itt_red`, `itt_kid`, `felint`, `sterling`, `explainer_builder`, `explainer_maya`, `explainer_sam`, `mv_hero`, `server_hero`, `server_owner`, `server_bully`, `server_griefer`, `server_mom`, `server_friend_a`, `server_friend_b`, `server_friend_c`.
- **Music (`assets/music/`)**: `InThisTownMusic.aac`, `in_this_town_sad.m4a` (`"loop": false`!), `explainer_bgm_loop.wav`, `up_happy.m4a`, `up_sad.m4a`.
- **Checks**:
  - `npm run preflight -- <slug>` (<0.1s schema, `@word`, SFX, & sad-loop check)
  - `npm run smoke -- <CompId>` (6-8 frame visual contact sheet `out/smoke/<slug>/sheet.png`)
  - `npm run ship -- <CompId>` (pre-render final checklist)
