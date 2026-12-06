# Topic Guide: `in-this-town`

**Channel identity:** Fast-paced fantasy folklore Shorts built around **one original weird rule + immediate emotional stakes (`0–8s`)**, deep human hurt/betrayal, and an unforgettable twist. **NEVER copy plot beats from reference films** and **NEVER stall for 30s on documentary lore.** Framing & eyelines **always depend on the scene**: don't zoom solo characters in `9:16` while twisting their head sideways off-screen (`"look": "cam"` when solo, or keep both actors in frame when they look at each other — and don't blindly unzoom everything wide!).

## Fast 5-Beat Structure

1. **Rule + Conflict Hook (`01–02`, `0–8s`)**: Frame 0 hits immediately on a clear face shot (`face_closeup` / `three_quarter` with `"look": "cam"` or compact `two_shot`) stating the supernatural rule + personal stake right away (*"In this town, breaking a promise turns someone who loves you to glass..."*).
2. **Isolated Scenes + Clean Cuts (`03–08`, `scene-a -> scene-b`)**: Build each location in its own isolated kebab-case set (`scene-a`, `scene-b`, `scene-c`), cut cleanly or use a foreground oak-pillar wipe *only where needed*, keep cast persistent inside each scene, and vary zoom/angles (`low_angle`, `dutch`, depth `over_shoulder`, `reaction_closeup`) per shot!
3. **Spreading Consequence (`09–14`)**: Real danger hits visually (`high_angle`, `dolly_zoom`, `floor_crack`, `storm`) before sunset/deadline.
4. **Emotional Truth (`15–22`, `in_this_town_sad.m4a`, `"loop": false`!)**: Switch BGM to **one non-looped `<= 39s` play of `assets/music/in_this_town_sad.m4a`**. Intimate `over_shoulder` / `dolly_zoom` confession breaking the curse.
5. **Loop Finale (`23–end`)**: Warm return (`InThisTownMusic.aac`) closing straight back into Frame 0.

## Hard Technical Specs

- **Length & Voice**: `70–160s` (`~320–430` words; never `<60s` or `>176s`). First-person, plain sentences (avoid hyphenated words).
- **Female Cast**: Use **`wide/itt_girl`** for girl characters (long chestnut hair + rose ribbon); place stairs backrests behind sitting pads (`add_porch`).
- `maxCuts: 3` (isolated 3D sets via foreground wood-wipe cuts; plan Shot Cards via [../CAMERA-MAP.md](../CAMERA-MAP.md)).
- Shader: `"default"`. Gold starter template: [templates/in_this_town_template.py](../templates/in_this_town_template.py).
