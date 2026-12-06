# Topic Guide: `in-this-town`

**Channel identity:** Fantasy / uncanny folklore Shorts built around **one weird town rule**, real human hurt/rivalry, a suspenseful deadline, and a deeply emotional payoff.

## Proven 6-Beat Structure (`in-this-town-nobody-can-let-their-flame-die`)

1. **Cold Rule Hook (`01`, Frame 0)**: State the rule in 1 punchy sentence: *"In this town, nobody was allowed to..."* Start immediately with the visual phenomenon on Frame 0 (`soulFlames`, `wallClocks`, `doors`, etc.).
2. **Rule Proof (`02`–`04`)**: Contrast what happens when people follow the rule vs break it (glowing warm love vs cold gray spark & crack/trap consequence).
3. **Childhood Wound & Rivalry (`05`–`15`)**: Show *who* made the hero doubt or hurt — real personal emotions (rejection, jealousy, locking a friend/sibling out), NOT random trivia.
4. **Escalating Countdown (`16`–`27`)**: Clock ticking (`wallClocks`), sprinting, midnight chimes (`sfx: "bell"`), ground cracking (`ShotBuilder.floor_crack`).
5. **Emotional Confession Bridge (`28`–`39`, CUT 1)**: Plunge (`cut=True`) into `add_void_chamber()`. Switch BGM in `sound.json` to **`assets/music/in_this_town_sad.m4a` with `"loop": false`** (~39s max — NEVER loop!). Keep quiet cave ambience + soft tether/`reach` reveal.
6. **Loop Twist Return (`40`–end)**: Warm return to Frame 0 street framing (`InThisTownMusic.aac`), closing the rule loop emotionally.

## Hard Technical Specs

- **Length & Voice**: `70–160s` (`~320–450` words; **never < 60s, never > 176s** — `178s` Shorts cap). First-person, plain 9-year-old sentences.
- `maxCuts: 1` (continuous camera glide across open `+Z` town; 1 cut only for deep abyss/flashback).
- Shader: `"default"` (cool starlit night + warm lanterns).
- Gold starter template: [templates/in_this_town_template.py](../templates/in_this_town_template.py).
- Full reference project: `projects/in-this-town-nobody-can-let-their-flame-die`.
