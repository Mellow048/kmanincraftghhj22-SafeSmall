# kmanincraft-SafeSmall — Universal Agent Map

Weak-model-safe (`200k` context / low-token) fork of Kmanincraft for automated vertical **Minecraft Shorts (`1080x1920`, 30 fps)** using real Java textures, Remotion Three Fiber, Edge-TTS, PocketSphinx word alignment, and procedural `sound.py` mixes.

> **DO NOT brute-force read `STORYTELLING.md` (1,406 lines) or `CAMERA-TECHNIQUES.md` (3,174 lines) upfront!** Follow the **4-Step Map** below, then jump ONLY to the cited file/lines for your task or symptom.

---

## 1. Mandatory Reading Order (~3,000 words total)

1. **[AGENTS.md](AGENTS.md)** — Workflow + ALL unbreakable rules (narration-visual match, ban scene reuse >2–3x, ban cast pop/teleport, **only players crouch**, `in_this_town_sad.m4a` on sad beats, `9:16` eyelines).
2. **ONE Topic Guide** — [topics/in-this-town.md](topics/in-this-town.md) | [topics/explainer.md](topics/explainer.md) | [topics/server-lore.md](topics/server-lore.md).
3. **[director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** + **[HOW-TO-WRITE-A-SCRIPT.md](HOW-TO-WRITE-A-SCRIPT.md)** + **[WHOLESOME-STORY-CRAFT.md](WHOLESOME-STORY-CRAFT.md)** — Ultra-compact Story Director router (`director/{story-craft,hook-craft,script-writing,human-writing,storyboarding}.md`) + `# clip ... wait 1.3` pauses & [STORYTELLING-MAP.md](STORYTELLING-MAP.md).
4. **[CAMERA-MAP.md](CAMERA-MAP.md)** — *"It depends on the scene"* framing, Shot Cards + line links into [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md).
5. **[CHEATSHEET.md](CHEATSHEET.md)** — `Stage`, `ShotBuilder`, `SAFE_BLOCKS`, UI overlays (`hud`, `tradeGui`, `craftGrid`, `actionBar`, `chickHud`, `chatHud`), skins & SFX.

---

## 2. Universal Symptom & Task Router (Read Only What You Need)

| Task / Failure to fix | Open ONLY this file / lines |
|---|---|
| **Story turns / AI voice / Weak 2s hook / Shot-intent plan** | [director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md) -> active ~1p sheet |
| **Narration & video mismatch ("just narrating, not showing")** | [STORYTELLING-MAP.md](STORYTELLING-MAP.md) & [STORYTELLING.md §2–6](STORYTELLING.md#L45-L412) |
| **Stuck in 1 plaza/scene (`SCENE_REUSE`, >2–3x) / Disappearing cast (`CAST_POP`)** | [AGENTS.md §6 Rules](AGENTS.md#L42-L54) & [STORYTELLING-MAP.md](STORYTELLING-MAP.md) |
| **Iron Golem or Villager crouching awkwardly** | Never use `crouch` on non-players (`AGENTS.md`); use `reach` / `headDrop` / `present` |
| **In This Town sad/deepening beat needs emotional music** | [topics/in-this-town.md](topics/in-this-town.md) (`assets/music/in_this_town_sad.m4a`, `"loop": false`) |
| **9:16 Side-Look Spam / Framing / Transition cuts** | [CAMERA-MAP.md](CAMERA-MAP.md) -> cited lines in [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md) |
| **Camera clips walls / LOOK_UNDERGROUND / SEE FAIL** | [scripts/mccheck/check/README.md](scripts/mccheck/check/README.md) & [CHEATSHEET.md](CHEATSHEET.md) |
| **Copy-paste Python project template** | `templates/in_this_town_template.py` / `explainer_template.py` / `server_lore_template.py` |

---

## Quick Setup

```bash
npm ci
python3 scripts/setup_assets.py
npm run check
```
