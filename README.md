# kmanincraft-SafeSmall

Weak-model-safe (`200k` context / low-token) fork of Kmanincraft for automated vertical **Minecraft Shorts (`1080x1920`, 30 fps)** using real Java textures, Remotion Three Fiber, Edge-TTS, PocketSphinx word alignment, and procedural `sound.py` mixes.

## Quick Pick by Channel

| Topic | Channel Style | Guide | Template & Gold Example |
|---|---|---|---|
| `in-this-town` | Weird supernatural rule + emotional betrayal + `in_this_town_sad.m4a` twist | [topics/in-this-town.md](topics/in-this-town.md) | [templates/in_this_town_template.py](templates/in_this_town_template.py) / `projects/in-this-town-nobody-can-let-their-flame-die` |
| `explainer` | Visual Zack-D style demonstration in bright Minecraft sets | [topics/explainer.md](topics/explainer.md) | [templates/explainer_template.py](templates/explainer_template.py) / `projects/why-your-brain-forgets-when-you-enter-a-room` |
| `server-lore` | SMP player mystery + `waves` build + `chatHud` + happy/sad/happy arc | [topics/server-lore.md](topics/server-lore.md) | [templates/server_lore_template.py](templates/server_lore_template.py) / `projects/the-player-who-boxed-everyone-in` |

## Core Docs

- [AGENTS.md](AGENTS.md) — workflow + unbreakable rules.
- [CAMERA-MAP.md](CAMERA-MAP.md) — **Read before camera picking:** `9:16` eyeline rules (*"It depends on the scene"*) + preset lookup into [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md).
- [CHEATSHEET.md](CHEATSHEET.md) — Complete `Stage`, `ShotBuilder`, FX, skin, and SFX reference.
- [scripts/mccheck/check/README.md](scripts/mccheck/check/README.md) — `gate.py` failure codes & tags.

## First-Time Setup

```bash
npm ci
python3 scripts/setup_assets.py
npm run check
```
