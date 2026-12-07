# Camera Map — SafeSmall Direction Guide

> **NEVER read all 3,175 lines of [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md).** It will waste your context. Pick your beat's emotion below, copy the `shot=` preset, and open ONLY the cited line numbers if you need details.

## 1. Emotion -> `ShotBuilder` Preset Table

| Story Beat / Emotion | Pass This `shot=` | Read Lines (Only If Needed) |
|---|---|---|
| Conversing / confronting | `two_shot` (within `1.6–2.2m`), depth-stacked `over_shoulder`, `three_quarter` (**keep both actors or target visible in 9:16!**) | [4.1–4.2, 10](CAMERA-TECHNIQUES.md#L704-L756) |
| Speaking intensely / crying / smiling | `face_closeup`, `reaction_closeup` | [2.9–2.10, 4.14](CAMERA-TECHNIQUES.md#L324-L366) |
| Villain / dominance / scary power | `low_angle`, `hero` | [3.3](CAMERA-TECHNIQUES.md#L461-L480) |
| Helpless / trapped / shrinking | `high_angle` | [3.2](CAMERA-TECHNIQUES.md#L441-L460) |
| Panic / lie / betrayal / dread | `dutch` (10–13° tilt) | [3.9](CAMERA-TECHNIQUES.md#L585-L608) |
| Shock / sudden realization | `dolly_zoom` (`58°->30°`), `ecu_eye` | [6.22, 2.12](CAMERA-TECHNIQUES.md#L1940-L1962) |
| Running / sneaking / chasing | `lead_front`, `follow_rear`, `ground_level` | [6.10–6.11, 3.8](CAMERA-TECHNIQUES.md#L1688-L1730) |
| Switching to a brand-new location | `wipe_out=True` -> next shot `cut=True, wipe_in=True, set_name="scene-b"` | [6.20, 6.25](CAMERA-TECHNIQUES.md#L1896-L2033) |

## 2. Where Characters Look & Framing (**"It Always Depends on the Scene"**)

> **NO rigid `"always do this / never do that"` formulas!** Every zoom, angle, and `"look"` choice **depends on the scene**.

1. **NEVER Force Solo Tight Shots to Look Sideways Off-Screen:**
   - In `9:16` vertical Shorts, zooming tight on ONE actor (`face_closeup`, `reaction_closeup`, tight `three_quarter` / `low_angle`) crops out people standing left or right.
   - If you put `"look": "other_actor"` when that actor is off-screen, the ONLY person in frame turns sideways staring into blank screen edge! There is nothing else on screen to look at except their face.
   - **Rule for tight solo focus:** Set `"look": "cam"` (and keep `|azimuth| <= 22°` around their facing) so we see their eyes and emotion clearly.
   - **Do NOT fix side-looks by unzooming every shot wide!** Match zoom + eyeline to the scene:
     - **Talking/reacting to someone else (`"look": "partner"`):** Put **BOTH** the looker and partner/object inside the `9:16` frame (`two_shot`, or foreground shoulder + midground face in depth `over_shoulder`).
     - **Brief look-aside when needed:** Looking away is fine *only* if the scene clearly needs it (tracking an on-screen prop/danger, looking right before a reveal cut, or hiding expression) — **it depends on the scene.**
2. **Easy `over_shoulder` Rule (`cam_director.py`):** `over_shoulder` / `ots_left` / `ots_right` aim from **behind `subject`** (`±134°`). To shoot Speaker B past Person A's shoulder, set `subject="personA"` (camera behind A looking at front-facing B beyond A) — NOT `subject="personB"`!
3. **Expansive Multi-Zone Worlds & Anti-Scene-Reuse (`2–3 max`, Depends on the Scene):** Worlds/villages are large! Put distinct neighborhoods (`12–16m` apart: cottages, windows, streets, wheat farms, cleric shops, forges, alleys) OR separate kebab-case sets (`scene-a`, `scene-b`). Returning to one spot `2–3` times max depends on the scene — NEVER camp `35s+` on 1 single plaza corner! Only add off-path `add_wipe_pillar` + `wipe_out=True` -> `cut=True, wipe_in=True` when changing locations cleanly.
4. **Never Disappear/Teleport Cast ON CAMERA & Only Players Crouch:** Keep active actors persistent in their zone (never pop extras in/out or snap them across rooms mid-scene). Use `"wide/itt_girl"` for girl leads, keep `oak_stairs` backrest 1m behind sitting pads, and **NEVER put `crouch` / `crouchRun` on Iron Golems, Villagers, Zombie Villagers, or non-player mobs** (only `player` characters crouch!).
5. **Show What Narration Lists:** If one line names multiple things (*"farmer grew wheat, cleric brewed potions, golem kept us safe"*), chain synced sub-shots (`"shots": [...]`) so every noun is literally framed on its word!

## 3. Mandatory Shot Card & Self-Grade (Before Code)

Add `card="..."` on each `sb.add_shot(...)` answering: `Purpose | Size+Preset | Continuity`, and grade yourself on **Variety 25% · Storytelling 25% · Execution 20% · Continuity 15% · Composition 15%** (`ShotBuilder` rejects 3 identical presets in a row!).

## 4. Viewer-First Director Rules (Zero Documentary Talking Heads)

1. **Every Shot Must Pay Rent ("Pass the Mute Test"):** Never just move the camera from Guy 1 -> Guy 2 while the narrator lectures like a documentary! If you mute the video, every beat must still show visible proof, transformation, emotional action, or readable Minecraft UI.
2. **Expand `explainer` & `server-lore` with Minecraft UI (`raw` in `CHEATSHEET.md`):** Use `hud` live counters (`PRICE`, `$`, `%`), `tradeGui` emerald price changes/discounts, `craftGrid` 3x3 cause-and-effect recipes, `actionBar` alerts, `chickHud` (`hearts`, `timer`, `inventory`), and `chatHud` whenever the scene needs clear proof or survival tension — **always depending on the scene** (don't plaster UI over every shot!).
3. **Hold UI & Contrast Pacing:** Contrast quiet holds (`hold`, ticking timer) with punchy reveals (`waves`, counter spike), and hold important UI/signs `~1.2–2.0s` so phone viewers can read them cleanly.
4. **Build Depth Along `Z`:** Stack foreground shoulder/prop -> midground lens-facing subject -> background witnesses/set along `Z` so `9:16` shots have depth without forcing off-screen side-looks.
