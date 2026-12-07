# How to Write a Script — Distilled from Every 20k–50k Hit & Owner Notes

> **Read before writing `narration.md`:** Pair with **[director/UNIVERSAL_STORY_DIRECTOR_MAP.md](director/UNIVERSAL_STORY_DIRECTOR_MAP.md)** (`hook-craft`, `script-writing`, `human-writing`, `storyboarding`)! Never sound like a textbook, documentary, or "wise old man" AI poem. Talk like a real 10-year-old kid telling a story to a friend!

## 1. Talk Normal (Kill AI Slop & Filler Spam)
- **BAD (AI prose):** *"No mud coat left. Just a monster crouching on wet dirt, clenched tight against the blow."*
- **GOOD (Human voice):** *"The mud washed off my face. I had no helmet left. I closed my eyes..."* (`wait 1.3s`!) *"Nothing happened? I opened my eyes, and the golem was handing me a flower."*
- **BAD (Filler spam):** *"Nobody knew why nobody liked me..."* -> Open naturally: *"In this town, I was hated by others."*

## 2. Use Real Emotional Pauses (`# clip <name> wait 1.3`)
`scripts/narration.py` supports silent breath holds natively! Whenever a heartbreaking pause or realization needs space to sink in (so viewers actually feel it instead of being machine-gunned), add `# clip <name> wait 1.3` right before the next cue in `narration.md`:
```
[24] I closed my eyes.
# clip 10-mercy wait 1.3
[25] Nothing happened?
```
Run fast (`0.08–0.12s` gaps) during comedy/chases, and let quiet pain/mercy breathe for `0.9–1.4s`!

## 3. Never Skip Bridges, Combat, Traps, or Reflections
- **Water reflection:** Use `raw.waterReflections` (`[{"actor": "kid", "waterY": -0.05}, ...]`) + steep look-down framing so viewers LITERALLY see faces reflected in translucent water!
- **Never skip middle payoffs:** If the hero wears a disguise, **show them hesitating, applying it, AND testing it on villagers/golem getting accepted first** before any later danger!
- **Real combat & trapping:** Have golems physically fight (`golemSmash`) and crack progressively (`low -> high`) before falling; visibly show enemies chasing and falling into open pits before trapdoors slam shut — NEVER just narrate what happened off-screen!
- **Organic curved villages:** Never put every house on one ruler-straight horizontal line! Curve/fork paths, stagger cottages on both sides, put the well at a 3-way junction, and match every spoken clause to its own synced `1–2s` cut (`shots: [...]` or tight cues), keeping `"look": "cam"` (live-tracked!) on solo tight `9:16` closeups. Never swing `ots_right` `-136°` across walls/tall mobs!
- **Music & Ending Flow:** Let `in_this_town_sad.m4a` (`"loop": false`) carry smoothly through tears & tender sunrise acceptance. On deeply emotional endings, **NEVER interrupt the feeling with `"like and subscribe"`** — let TTS finish over welcoming villagers jumping with joy, then gently `fadeBlack` to black!
- **TTS Tone, `"Wait."`, Costume & Engine Traps:** NEVER open clips with `"Wait."` or use `!` (causes loud `edge-tts` timbre/volume spikes!). NEVER write *"forgot my helmet"* if they wore none. Keep `mudTints` `0.0` until impact frame (not from `f=0`), NEVER call `"rise"` on ground actors (`rise` spins them 180°!), and use `eyelids` + `wait 2.0` for realistic closing-eye POV tension!
