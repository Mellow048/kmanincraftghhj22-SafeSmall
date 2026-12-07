# Storyboarding & Shot Grammar — Zero Lazy Single-Cam Shots

Every shot in `build_autokey.py` needs ONE sharp visual job — never park a passive camera on a still face while voiceover explains the plot!

## 9 Valid Visual Jobs (`card=`)
- `orient` (wide sunrise/village street), `show` (action matching VO word), `prove` (water reflection / open empty pit -> trapped zombies), `contrast` (smooth face vs mossy green reflection), `reveal` (golem holding flower in rain), `react` (tight face closeup on `@word`), `joke` (pigs watching splash), `breathe` (1.3s silent hold, rain dripping), `motif` (red poppy passed from golem to kid to shoulder ride).

## Non-Negotiable Direction Floor
1. **Cut/Pan Inside Every Multi-Event Line:** Never let Shot `N` stay pointed at Kid while VO describes Golem fighting or Zombies falling! Use `"shots": [...]` with explicit `start: "@word"` + `"move": "cut"` or `"whip"` synced to exact nouns.
2. **Match Camera Energy to Action:** Fast chase/combat -> dynamic low/dutch angles (`fov: 54`, short 1–2s cuts, `shake`, `bursts`, `golemSmash`, zombies flying on `keys`!). Quiet mercy -> slow macro push onto wet green face & poppy.
3. **Clear Unblocked Foreground:** Never let pigs, zombies, or villagers stand between camera and hero (keep background cast North/sides `-Z`, hero facing cleanly toward open `+Z` camera lens!).
4. **Strict Eyeline Integrity (`9:16`):** Only use `"look": partner` when BOTH fit comfortably (`two_shot` / wide dialogue) AND the partner isn't behind the actor's head away from the lens! On solo zoomed reactions (`happy_tears`, `shock`), use `"look": "cam"` + warm `rim` key light so BOTH eyes shine cleanly.
5. **Organic Worlds & Real Lighting:** Build curved paths, distinct set districts, clear `waterReflections` basins (`waterY`, `zOffset`), `storm` -> mist -> golden sunrise color script progression!
6. **Zero Spin/Wall/Tint/Ending Traps:** NEVER call `"rise"` on a ground mob (`rise` skydiving-spins 180° — animate `tilt` via `keys`!), NEVER put `ots` behind cottage walls (`-136°`), hold disguise `mudTints` at `0.0` right up to `@splash-2` (not linearly from `f=0`!), use `eyelids` + POV looking down->up for closing-eyes suspense, and on emotional endings let TTS finish over a joyful rear homecoming walk + `fadeBlack` (no noisy CTA interruption!).
