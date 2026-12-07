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
- `st.add_wipe_pillar(x, z, h=5, block="oak_log")` -> foreground beam for invisible whip-wipe cuts (`wipe_out=True` / `wipe_in=True`).
- `Stage.write_variant(sets_dir, "scene-a", st.build_voxel("scene-a"))` (`set_id` MUST be kebab-case like `scene-a` — never underscores!).
- `Stage.write_anchors(sets_dir, "scene-a", shot_ids, spots_dict, shot_sets={...})`

## 2. `ShotBuilder` API (`anim/build_autokey.py`)

- `sb = ShotBuilder(topic="in-this-town"|"explainer"|"server-lore")`
- `sb.add_shot(sid, *, set_name="scene-a", subject="hero"|"girl", shot="three_quarter"|"over_shoulder"|"ots_right"|"face_closeup"|"reaction_closeup"|"low_angle"|"high_angle"|"dutch"|"follow_rear"|"lead_front"|"dolly_zoom"|"ground_level"|"ecu_eye"|"static_lock", wipe_out=False, wipe_in=False, card="Purpose|Size|Continuity", figs={...}, acts={...}, raw={...}, shake=[[f, amp]], cut=False)`
- `ShotBuilder.floor_crack(x0, z0, x1, z1, f=12, color="#ff4040")` -> returns `(blockfx, outlines)` tuple.
- `sb.write(proj_dir)` -> enforces anti-repetition (rejects `>=3` consecutive identical `shot` presets!), writes `anim/autokey.json`, syncs `anim/project.json` & `shots.json`.

- **Eyeline (`look`) in `figs` ("It depends on the scene"):** For tight solo shots (`face_closeup`, `reaction_closeup`, solo `low_angle`/`three_quarter`), set `"look": "cam"` so the lead doesn't stare sideways off-screen. Only set `"look": "partner"` when BOTH characters/objects stay inside the `9:16` frame (`two_shot`, depth `over_shoulder`) or a brief action beat motivates looking aside — do NOT solve side-looks by unzooming everything!
- **What `ShotBuilder` auto-fixes for you:**
1. Preserves 3D OTS / High / Low / Dutch / Follow angles (`cam_director.py` presets) while protecting frontal `wide`/`two_shot` shots.
2. Adds `exit:<id>@0-12` on every blended arrival and `block_ecu` on intentional wood-pillar wipes (`wipe_out`/`wipe_in`).
3. Warns if a character disappears mid-scene (`Scene persistence`).
4. Lower `soulFlames`/`tethers` Y offset when sitting; auto-translates `walk["frames"]`.

## 3. Valid `acts`, FX, Skins, and Audio

- **Acting `kind`**: `talk`, `wave`, `point`, `crouch` (**PLAYERS ONLY!** — never use `crouch`/`crouchRun` on Iron Golems, Villagers, or non-player mobs; use `reach`/`headDrop`/`present`/`golemSmash`!), `golemSmash` (Golem double-arm combat fling!), `sit`, `kneel`, `fallBack`, `shrug`, `nod`, `headShake`, `headDrop`, `doubleTake`, `reach`, `punch`, `place`, `thumbsUp`, `armsUp`, `present`, `badge` (`badge: "?"|"!"`), `expr` (`expr: "neutral"|"shock"|"happy"|"sad"|"angry"|"worried"|"excited"|"happy_tears"`).
- **Safe Farm/Town Blocks Added to `SAFE_BLOCKS`:** `wheat` (`wheat[age=7]`), `farmland` (`farmland[moisture=7]`), `hay_block`, `poppy`, `dandelion`, `short_grass`, `fern`, `cauldron` (`water_cauldron[level=3]`), `barrel`, `anvil`, `iron_block`, `furnace`, `mud`, `packed_mud`, `coarse_dirt`, `podzol`, `oak_trapdoor` (`brewing_stand` & `splash_potion` work cleanly as `props` items!).
- **Scene Persistence, Curved Villages & Water Reflections:** Build organic curved/intersecting paths & staggered houses on both sides (NEVER a flat ruler-straight strip!). Use `raw.waterReflections: [{"actor": "kid", "waterY": -0.05}]` under water surfaces to render real upside-down face reflections, `# clip <name> wait 1.3` in `narration.md` for emotional silence holds, and `"mudTints": {"kid": [[0, 1.0]]}` for mud disguise/rain wash-off.
- **FX inside `raw`**: `doors`, `signs`, `items`, `waves`, `blockfx`, `outlines`, `cracks` (vertical walls only: `face` + `from`), `soulFlames`, `tethers`, `wallClocks`, `chatHud`, `hud`, `actionBar`, `craftGrid`, `tradeGui`, `difficulty`, `chickHud`, `fallingBlocks`, `bursts`, `waterReflections`, `mudTints`, `tags`.
- **Wide skins (`wide/<name>`)**: `itt_red`, **`itt_girl`** (female lead w/ long hair + rose ribbon), `itt_kid`, `felint`, `sterling`, `explainer_builder`, `explainer_maya`, `explainer_sam`, `mv_hero`, `server_hero`, `server_owner`, `server_bully`, `server_griefer`, `server_mom`, `server_friend_a`, `server_friend_b`, `server_friend_c`.
- **Music (`assets/music/`)**: `InThisTownMusic.aac`, `in_this_town_sad.m4a` (`"loop": false`!), `explainer_bgm_loop.wav`, `up_happy.m4a`, `up_sad.m4a`.
- **Checks**:
  - `npm run preflight -- <slug>` (<0.1s schema, `@word`, SFX, & sad-loop check)
  - `npm run smoke -- <CompId>` (6-8 frame visual contact sheet `out/smoke/<slug>/sheet.png`)
  - `npm run ship -- <CompId>` (pre-render final checklist)

## 4. Built-In Minecraft UI Overlays (Inside `raw={...}`)

Use selectively (**it depends on the scene**) to show real proof/stakes in `explainer` and `server-lore` instead of static talking-head cuts (textures live in `public/mc-preview/_fx/` via `stage_composition.py`):
- **`hud`** (live animated counter, clear of captions): `[{"label": "PRICE", "keys": [[0, 1], [40, 500]], "unit": "$", "x": 8, "y": 12}]`
- **`actionBar`** (centered vanilla alert line): `{"text": "Spawn is protected.", "f0": 4, "f1": 54, "color": "red"}`
- **`chatHud`** (SMP bottom-left chat): `{"lines": [{"f": 6, "sender": "Kai", "text": "STOP TROLLING", "color": "#ff5555"}]}`
- **`craftGrid`** (3x3 crafting UI, slot `0..8` + `"out"`): `{"f0": 4, "f1": 58, "fills": [{"slot": 4, "item": "item/iron_ingot", "f": 8}, {"slot": "out", "item": "block/iron_block", "f": 28}], "flash": 26}`
- **`tradeGui`** (Villager Trade GUI w/ price drop): `{"f0": 4, "f1": 68, "portrait": {"face": "villager"}, "rows": [{"give": [{"item": "item/emerald", "n": 38}], "get": {"item": "item/enchanted_book"}, "price": {"n": 38, "strike": 22, "to": 1}}]}`
- **`chickHud`** (survival HUD): `{"hearts": {"keys": [[0, 20], [28, 2]]}, "timer": {"table": [[0, 10.0], [60, 0.0]], "warn": 3}}` (also supports `inventory`, `labels`, `itemIcons`, `bigHeart`)
