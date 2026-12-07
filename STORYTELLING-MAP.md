# Storytelling Map — SafeSmall Story & Directing Index

> **NEVER read all 1,407 lines of [STORYTELLING.md](STORYTELLING.md) upfront.** Pair **[director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** (`story-craft`, `hook-craft`, `script-writing`, `human-writing`, `storyboarding`) + **[WHOLESOME-STORY-CRAFT.md](WHOLESOME-STORY-CRAFT.md)** BEFORE writing `narration.md` or sets, and open ONLY the cited line numbers in [STORYTELLING.md](STORYTELLING.md) for the exact beat or problem you need.

---

## 1. Six Unbreakable Visual Storytelling Rules

1. **Narration = Visual Action ("Show, Don't Tell"):**
   - Every spoken line MUST appear visibly ON SCREEN on or before its words. Say *"farmer grew wheat, cleric brewed potions"* -> show the **farmer in wheat crops** and **cleric at a brewing stand with potions** (never leave the camera focused on an unrelated mob!).
   - Never let characters stand like talking statues while the narrator explains the plot. Show them **walking up, seeking attention, reacting, and experiencing rejection/consequence** (`Muted Video Test`).
2. **Ban Reusing One Scene Over & Over (`SCENE_REUSE` — 2–3 Max, Depends on the Scene):**
   - Villages and towns are **large**. Never camp `35s+` or an entire film in the exact same `6x6m` plaza spot! Build distinct districts/locations and travel through them. Reusing a set `2–3` times max is okay when the scene earns a callback, NEVER `8+` consecutive/clustered shots in one corner.
3. **Zero Enabling/Disabling or Teleporting Cast ON CAMERA (`CAST_POP`):**
   - Keep characters persistent where they belong; never pop actors in/out or snap them across the street on non-cut transitions inside the same scene.
4. **Only Players Crouch (`mob == "player"`):**
   - **NEVER put `"crouch"` or `"crouchRun"` on Iron Golems, Villagers, Zombie Villagers, or other non-player mobs!** It breaks their proportions into weird bent boxes (`ShotBuilder` + `preflight` reject it). Use `reach(target=...)`, `headDrop`, `nod`, or `present` instead; keep `crouch` strictly for `player` characters.
5. **Use Sad Music When Deepening / Sad (`in_this_town_sad.m4a`, `"loop": false`):**
   - For `in-this-town`, whenever a deepening, sad, rejection, reveal, or tender mercy beat hits, schedule **`assets/music/in_this_town_sad.m4a` (`"loop": false`)** in `sound.json` `music.sections`.
6. **Scene-Driven Performance & Continuity:**
   - Track positions, objects, injuries, light progression (`day -> dusk -> night`), and reactions (`Action -> Reaction -> Consequence`) across shots.

---

## 2. Exact Lookup Table ([STORYTELLING.md](STORYTELLING.md))

| What you need right now | Read ONLY these lines |
|---|---|
| **Show, Don't Tell (`Fear / Sadness / Happiness` examples)** | [§2 Show Don't Tell](STORYTELLING.md#L45-L141) |
| **Character Arc & Physical Body/Face Performance** | [§3–4 Character & Body](STORYTELLING.md#L144-L316) |
| **Scene Purpose & `Action -> Reaction -> Consequence`** | [§5–6 Cause & Effect](STORYTELLING.md#L319-L412) |
| **Showing Relationships, Rejection, Environment & Motifs** | [§7–8 Relationships & World](STORYTELLING.md#L415-L506) |
| **Cutting Narration Repeat, Silence & Fast/Slow Pacing** | [§9–10 Narration & Rhythm](STORYTELLING.md#L509-L650) |
| **7-Phase Short Structure & Visual Beat Template** | [§11–12 Structure & Beats](STORYTELLING.md#L653-L837) |
| **Directing Loss, Reunion, Betrayal, Fear & Sacrifice** | [§13 Emotional Scenes](STORYTELLING.md#L840-L887) |
| **Fixing Dead Cast, 3-Layer Sound & Continuity** | [§14–17 Interaction & Logic](STORYTELLING.md#L890-L1063) |
| **7 Banned Failures + Script-to-Action Repair + 3 Tests** | [§18–23 Failures & Tests](STORYTELLING.md#L1066-L1407) |
