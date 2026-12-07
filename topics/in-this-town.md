# Topic Guide: `in-this-town`

**Channel identity:** Touching, wholesome fantasy folklore Shorts built around **one original premise + immediate curiosity hook (`0–2s`, e.g. *"In this town, I was hated by others."*)**, vivid visual contrast (`2–14s`), deep empathy, and an **earned, heartwarming good ending** ([WHOLESOME-STORY-CRAFT.md](../WHOLESOME-STORY-CRAFT.md)). **Speak naturally — NEVER spam filler phrases (`"nobody knows why nobody nobody"`)**, **NEVER copy plot beats from reference films**, **NEVER stall for 30s on documentary lore**, and **follow [STORYTELLING-MAP.md](../STORYTELLING-MAP.md)** (*Show, Don't Tell*): when narration names wheat/potions/mud/rain/flower, SHOW them visibly at that exact second! **Ban reusing the same scene (`2–3 max` depending on the scene — never camp `35s+` in one plaza)**, **ban popping/teleporting characters on camera**, and **NEVER make Iron Golems/Villagers/non-player mobs `crouch`** (only players crouch). Framing & eyelines **always depend on the scene** (`"look": "cam"` on solo tight `9:16` focus, or keep both actors in frame when looking at each other).

## Fast 5-Beat Structure

1. **Rule + Conflict Hook (`01–02`, `0–8s`)**: Frame 0 hits immediately on clear action + clear face/interaction (**show** the kid walking up, trying to get attention, and visibly being rejected) stating the rule + personal stake right away.
2. **Multi-Zone Travel & Action (`03–08`, distinct village/world areas or `scene-a -> scene-b`)**: Build a large village/town with distinct areas (`12–16m` apart: wheat farm, potion shop, cottages, alley) or isolated sets (`scene-a`, `scene-b`, `scene-c`). Keep cast persistent inside each scene, vary zoom/angles (`low_angle`, `dutch`, depth `over_shoulder`, `reaction_closeup`), and use `"shots": [...]` when narration lists multiple visuals!
3. **Spreading Consequence (`09–14`)**: Real danger hits visually (`high_angle`, `dolly_zoom`, `floor_crack`, `storm`) before sunset/deadline.
4. **Emotional Truth (`15–22`, ALWAYS use `in_this_town_sad.m4a`, `"loop": false`!)**: Whenever something deepening, sad, rejection, confession, or tearful mercy hits, switch BGM in `sound.json` `music.sections` to **one non-looped `<= 39s` play of `assets/music/in_this_town_sad.m4a` (`"loop": false`)**. Intimate `over_shoulder` / `dolly_zoom` / gentle `reach` payoff.
5. **Loop Finale (`23–end`)**: Warm return (`InThisTownMusic.aac`) closing straight back into Frame 0.

## Hard Technical Specs

- **Length & Voice**: `70–160s` (`~320–430` words; never `<60s` or `>176s`). First-person, plain sentences (avoid hyphenated words).
- **Female Cast**: Use **`wide/itt_girl`** for girl characters (long chestnut hair + rose ribbon); place stairs backrests behind sitting pads (`add_porch`).
- `maxCuts: 3` (isolated 3D sets via foreground wood-wipe cuts; plan Shot Cards via [../CAMERA-MAP.md](../CAMERA-MAP.md)).
- Shader: `"default"`. Gold starter template: [templates/in_this_town_template.py](../templates/in_this_town_template.py).
- **Owner Master Benchmark:** Read [how-to-make-a-perfect-short-by-the-owner.md](how-to-make-a-perfect-short-by-the-owner.md) before directing any `in-this-town` short!
