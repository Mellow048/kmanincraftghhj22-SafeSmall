# Agent Guide — Kmanincraft SafeSmall

Read ONLY: `AGENTS.md` + `CAMERA-MAP.md` + `CHEATSHEET.md` + one `topics/<topic>.md`. (Never read `CAMERA-TECHNIQUES.md` in full — use line links in `CAMERA-MAP.md`!)
**NEVER write raw `.voxel.json` or `autokey.json` by hand.** Always edit `sets/build_sets.py` (`Stage`) and `anim/build_autokey.py` (`ShotBuilder`).

## 8-Step Workflow

1. **Scaffold** (generates `sets/build_sets.py`, `anim/build_autokey.py`, `narration.md`, `sound.json`, registers `src/Root.tsx`):
   ```bash
   npm run new -- "Your Title" --topic in-this-town   # or explainer | server-lore
   ```
2. **Cinematography Pass BEFORE Animating**: Open [CAMERA-MAP.md](CAMERA-MAP.md), choose zoom, angle, and `"look"` based on the scene (**"it depends on the scene"** — never spam rigid templates!). On tight solo `9:16` focus shots, keep `"look": "cam"` (don't twist zoomed faces sideways at off-screen characters, and don't solve it by unzooming everything!). Self-grade **Variety 25% · Storytelling 25% · Execution 20% · Continuity 15% · Composition 15%**.
3. **Write Script & Builders**: Check `topics/<topic>.md` and `templates/<topic>_template.py`. Edit `narration.md` (hit conflict inside 8s, NO 30s documentary stall, NO copying plots!), `sound.json`, `sets/build_sets.py`, and `anim/build_autokey.py` (with `card="..."` per shot).
4. **Voice + Word Alignment**:
   ```bash
   python3 scripts/tts.py <slug>
   python3 scripts/narration.py build <slug> --require-alignment
   ```
   Every `[01]..[NN]` line in `narration.md` becomes a shot ID. Duration must stay `< 178s`.
4. **Mix Audio**:
   ```bash
   python3 scripts/sound.py build <slug>
   ```
   Check available SFX anytime via `python3 scripts/sound.py list`.
5. **Rebuild & Stage**:
   ```bash
   python3 scripts/stage_composition.py <CompId>
   ```
   This auto-runs stale `build_sets.py` / `build_autokey.py`, runs fast `preflight.py`, stages textures/geometry, builds `direction.json`, and runs `gate.py`.
6. **Visual Smoke Check** (renders 6-8 thumbnails into one contact sheet):
   ```bash
   npm run smoke -- <CompId>
   ```
   Inspect `out/smoke/<slug>/sheet.png` visually: verify faces are lit, text signs are readable, zero camera walls, zero floating props, and FX trigger visibly.
7. **Thumbnail & Ship Gate**:
   ```bash
   python3 scripts/thumbnail.py --comp <CompId> --frame 110 --line1 "TOP" --line2 "BOTTOM" --line2-color red --out thumbnails/thumb_<slug>.png
   npm run ship -- <CompId>
   ```
   Always run `npm run ship -- <CompId>` before finishing or rendering in CI.

## 6 Unbreakable Rules

1. **9:16 Eyelines ("It Depends on the Scene")**: Keep camera clear on `+Z` (`z >= 8`, buildings `z <= 3`, path `z = 4..7`, `add_house` checks `z0 + d - 1 <= 3`). On tight solo shots, use `"look": "cam"` so faces connect with viewers; ONLY use `"look": partner` when both actors/targets fit in the `9:16` frame (or when that specific shot motivates looking aside). Don't mechanically unzoom every shot!
2. **Only use `SAFE_BLOCKS`** from `scripts/safecraft.py`. Never use `iron_bars`, `oak_fence`, `bell`, or `*_wall` (all trigger multipart/STALE errors).
3. **Never pass `"box"` to `raw.cracks`**. `Crack.tsx` only draws vertical wall cracks (`face` + `from`). Use `ShotBuilder.floor_crack(x0, z0, x1, z1)` for ground cracks!
4. **Only use exact `"@word"` cues** that actually appear in that shot's line inside `narration.md`.
5. **Use `"loop": false`** whenever scheduling `assets/music/in_this_town_sad.m4a` (39.2s non-looping emotional bridge).
6. **Keep words clean, visual & high-value**: What the narrator says MUST match visible proof/action on screen — never just bounce the camera between idle talking guys! Expand **`explainer`** & **`server-lore`** using built-in Minecraft UI (`hud`, `tradeGui`, `craftGrid`, `actionBar`, `chickHud`, `chatHud` in [CHEATSHEET.md](CHEATSHEET.md)) when the scene needs clear proof or survival tension.
