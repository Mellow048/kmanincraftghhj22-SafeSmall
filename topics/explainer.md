# Topic Guide: `explainer`

**Channel identity:** Fast, bright, ultra-clear visual explainers (`explainer-clean` shader, crisp `clean-sans` captions, open `+Z` demonstration sets).

## Proven 5-Beat Structure (`why-your-brain-forgets-when-you-enter-a-room`)

1. **Relatable Hook (`01`, Frame 0)**: Immediately pose the everyday "why does this happen?" question with `badge: "?"` and a clear 3D sign (`signs`).
2. **Everyday Confusion (`02`–`04`)**: Act out the problem directly in Minecraft (e.g., forgetting why you walked through a doorway, dropping/placing an item).
3. **Core Mechanism (`05`–`08`)**: Explain the *why* using concrete in-world metaphors (`ROOM 1 SAVE` vs `ROOM 2 NEW`, animated `doors`, `floor_crack` boundary line).
4. **Side-by-Side Test (`09`–`14`)**: Contrast working vs failing case with props (`items`, `redstone_lamp`, `signs`).
5. **Loop Punchline (`15`)**: Return seamlessly to the opening location (`01`) so the final line loops into Frame 0.

## Critical Quality Rules (Zero Talking-Head Documentaries)

- **Show Value on Screen — Never Camp 1 Scene or Move Between Talking Heads ([STORYTELLING-MAP.md](../STORYTELLING-MAP.md)):** Never just swing the camera from Felint to Sterling while the voice lectures, and never trap `35s+` in 1 corner! Pass the **Mute Test**: every beat must show concrete proof, cause -> effect, or readable Minecraft UI. Keep cast persistent (no popping/teleporting on camera) and NEVER `crouch` non-player mobs.
- **Expand Storytelling with Built-In Minecraft UI (`CHEATSHEET.md` §4):** Use `raw.tradeGui` (live emerald price spikes/discounts), `raw.craftGrid` (3x3 ingredients -> result), `raw.hud` (climbing/dropping counters like `PRICE` / `SUPPLY` / `%`), `raw.actionBar`, and `raw.chickHud` (`hearts`, `timer`, `inventory`) alongside physical 3D props (`brains`, `muscleGates`, `pouches`, `signs`, `doors`, `items`, `waves`). Hold UI panels `~1.2–2.0s` cleanly above captions!
- **Narrate ONLY what the viewer literally sees on screen.** Never read technical anatomy or muscle/brain-region jargon over unrelated redstone or plain oak blocks!
- **9:16 Eyelines ("It Depends on the Scene"):** When solo-focusing Felint or Sterling, keep `"look": "cam"` so eyes connect; only look across at each other when BOTH sit clearly in frame (`two_shot`, depth `over_shoulder`).
- **Length & Cast**: `55–95s` (`~180–300` words). Leads: **Felint** (`wide/felint`) + **Sterling** (`wide/sterling`). Bright sets (`sky="day"`, `lamp_on`), `maxCuts: 7`.
- Gold starter template: [templates/explainer_template.py](../templates/explainer_template.py).
- Full reference project: `projects/why-your-brain-forgets-when-you-enter-a-room`.
