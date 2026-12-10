# Agent Guide — Kmanincraft SafeSmall

**Universal Reading Order (NEVER brute-force read `STORYTELLING.md` or `CAMERA-TECHNIQUES.md` in full):**
Open ONLY: `AGENTS.md` -> [topics/how-to-make-a-perfect-short-by-the-owner.md](topics/how-to-make-a-perfect-short-by-the-owner.md) (for `in-this-town`) -> ONE `topics/<topic>.md` -> [director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md) -> [HOW-TO-WRITE-A-SCRIPT.md](HOW-TO-WRITE-A-SCRIPT.md) -> [STORYTELLING-MAP.md](STORYTELLING-MAP.md) -> [CAMERA-MAP.md](CAMERA-MAP.md) -> [CHEATSHEET.md](CHEATSHEET.md) -> use line links or the **[Router in README.md](README.md)** when needed!
**NEVER write raw `.voxel.json` or `autokey.json` by hand.** Always edit `sets/build_sets.py` (`Stage`) and `anim/build_autokey.py` (`ShotBuilder`).

## 8-Step Workflow

1. **Scaffold** (`sets/build_sets.py`, `anim/build_autokey.py`, `narration.md`, `sound.json`, `src/Root.tsx`):
   ```bash
   npm run new -- "Your Title" --topic in-this-town   # or explainer | server-lore
   ```
2. **Story Director & Visual Show Pass BEFORE Sets/Code**: Check [director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md) (read ONLY the active ~1-page specialist in `director/`: `story-craft.md`, `hook-craft.md`, `script-writing.md`, `human-writing.md`, `storyboarding.md`), [STORYTELLING-MAP.md](STORYTELLING-MAP.md) & [WHOLESOME-STORY-CRAFT.md](WHOLESOME-STORY-CRAFT.md) to make every story **touching, wholesome, with a good ending**, natural conversational speech (no AI tells or `"nobody knows why"` spam), visible actions + reactions (**Muted Video Test**), and distinct locations across a real town/world (**never camp 1 plaza corner!**).
3. **Cinematography Pass BEFORE Animating**: Open [CAMERA-MAP.md](CAMERA-MAP.md), choose zoom, angle, and `"look"` from the scene (**"it depends on the scene"** — never spam rigid templates!). Keep `"look": "cam"` on tight solo `9:16` focus shots (don't twist zoomed faces sideways off-screen, and don't unzoom everything!). Self-grade **Variety 25% · Storytelling 25% · Execution 20% · Continuity 15% · Composition 15%**.
4. **Write Script & Builders**: Check `topics/<topic>.md` and `templates/<topic>_template.py`. Edit `narration.md` (hit conflict inside 8s, NO 30s documentary stall, NO copying plots!), `sound.json`, `sets/build_sets.py`, and `anim/build_autokey.py` (`card="..."` per shot).
5. **Voice + Word Alignment**:
   ```bash
   python3 scripts/tts.py <slug>
   python3 scripts/narration.py build <slug> --require-alignment
   ```
   Every `[01]..[NN]` line in `narration.md` becomes a shot ID. Duration must stay `< 178s`.
6. **Mix Audio (`in_this_town_sad.m4a` on sad/deepening beats!)**: Edit `sound.json` (`<= -14 LUFS`; in `in-this-town`, switch `music.sections` to `assets/music/in_this_town_sad.m4a` with `"loop": false` whenever something deepening, sad, rejection, or mercy occurs!), then run `python3 scripts/sound.py build <slug>`. Check SFX via `python3 scripts/sound.py list`.
7. **Rebuild, Stage & Light Smoke Check**:
   ```bash
   python3 scripts/stage_composition.py <CompId>
   npm run smoke -- <CompId>
   ```
   Inspect `out/smoke/<slug>/sheet.png`: verify narration-synced props/actions, faces lit, signs readable, zero camera walls, zero teleporting cast. Render full/patch MP4s in GitHub Actions (use `scripts/patch_glue.py` for localized fixes; use `nice -n 19` for any local CPU work).
8. **Thumbnail & Ship Gate**:
   ```bash
   python3 scripts/thumbnail.py --comp <CompId> --frame 110 --line1 "TOP" --line2 "BOTTOM" --line2-color red --out thumbnails/thumb_<slug>.png
   npm run ship -- <CompId>
   ```

## Unbreakable Rules (Never Strip)

1. **Narration-Visual Sync ("Show, Don't Tell"):** Whatever the narrator says MUST physically appear & happen ON SCREEN at or before its `@word` (say *"wheat & potions"* -> use `"shots": [...]` sub-shots to show **farmer in wheat** then **cleric brewing potions**, NEVER stare at an unrelated golem!). Make characters walk streets, try to get attention, react, and visibly show rejection/consequences.
2. **Ban Scene Reuse Over & Over (`SCENE_REUSE` — 2–3 max, depends on the scene):** Worlds and villages are large! Build distinct neighborhoods (`12–16m` apart: cottages, windows, streets, wheat farms, cleric shops, libraries, forges, alleys) or isolated sets (`scene-a`, `scene-b`). Returning `2–3` times max depends on the scene; NEVER trap `35s+` or a whole short in one 6x6m plaza!
3. **Ban Enabling/Disabling or Teleporting Cast ON CAMERA (`CAST_POP`):** Keep active cast persistent in the same area; never pop characters in/out or snap them across rooms on continuous blends.
4. **Only Players Crouch (`crouch` / `crouchRun`):** NEVER call `crouch` on Iron Golems, Villagers, Zombie Villagers, or any non-player mob (it bends blocky/robed rigs awkwardly; `ShotBuilder` & `preflight` reject it). Use `reach(target=...)`, `headDrop`, `nod`, `present`.
5. **9:16 Eyelines ("It Depends on the Scene"):** Camera free on `+Z` (`z >= 8`, buildings `z <= 3`, path `z = 4..7`). On tight solo shots, use `"look": "cam"`; ONLY use `"look": partner` when both fit in `9:16` (`two_shot`, depth `over_shoulder`) or a shot specifically calls for looking aside.
6. **Valid Blocks, Cracks, `@words`, Audio & UI Value:** Only use `SAFE_BLOCKS` (includes `wheat`, `farmland`, `hay_block`, `poppy`, `short_grass`, `cauldron`, `barrel`, `anvil`; never `iron_bars`, `*_fence`, `bell`, `*_wall`); never pass `"box"` to `raw.cracks` (use `ShotBuilder.floor_crack`); only valid `@words`; `"loop": false` on `in_this_town_sad.m4a`; expand `explainer` & `server-lore` selectively with UI (`hud`, `tradeGui`, `craftGrid`, `actionBar`, `chickHud`, `chatHud` in [CHEATSHEET.md](CHEATSHEET.md)).
