# Camera Map — SafeSmall Direction Guide

> **NEVER read all 3,175 lines of [CAMERA-TECHNIQUES.md](CAMERA-TECHNIQUES.md).** It will waste your context. Pick your beat's emotion below, copy the `shot=` preset, and open ONLY the cited line numbers if you need details.

## 1. Emotion -> `ShotBuilder` Preset Table

| Story Beat / Emotion | Pass This `shot=` | Read Lines (Only If Needed) |
|---|---|---|
| Conversing / confronting | `over_shoulder`, `ots_right`, `three_quarter` (**BAN flat side-view spam!**) | [4.1–4.2, 10](CAMERA-TECHNIQUES.md#L704-L756) |
| Speaking intensely / crying / smiling | `face_closeup`, `reaction_closeup` | [2.9–2.10, 4.14](CAMERA-TECHNIQUES.md#L324-L366) |
| Villain / dominance / scary power | `low_angle`, `hero` | [3.3](CAMERA-TECHNIQUES.md#L461-L480) |
| Helpless / trapped / shrinking | `high_angle` | [3.2](CAMERA-TECHNIQUES.md#L441-L460) |
| Panic / lie / betrayal / dread | `dutch` (10–13° tilt) | [3.9](CAMERA-TECHNIQUES.md#L585-L608) |
| Shock / sudden realization | `dolly_zoom` (`58°->30°`), `ecu_eye` | [6.22, 2.12](CAMERA-TECHNIQUES.md#L1940-L1962) |
| Running / sneaking / chasing | `lead_front`, `follow_rear`, `ground_level` | [6.10–6.11, 3.8](CAMERA-TECHNIQUES.md#L1688-L1730) |
| Switching to a brand-new location | `wipe_out=True` -> next shot `cut=True, wipe_in=True, set_name="scene-b"` | [6.20, 6.25](CAMERA-TECHNIQUES.md#L1896-L2033) |

## 2. Clean 3D Staging Rules (Prevent Old Mistakes)

1. **Isolated 3D Sets + Wood-Pillar Wipe Cuts:** Never put 5 scenes in a long side-by-side row! Build separate kebab-case `.voxel.json` sets (`scene-a`, `scene-b`, `scene-c`), place a foreground pillar (`st.add_wipe_pillar(x, z)`), and sweep across it cleanly with `wipe_out=True` -> `cut=True, wipe_in=True`.
2. **Never Disappear Cast Mid-Scene:** Keep every actor inside that active set until they walk away or the scene cuts.
3. **Zero Clipping Bench Seats & Real Girl Skins:** `add_porch` / `add_classroom` puts backrest stairs 1m behind seat coords automatically — never put `oak_stairs` on top of an actor's feet. Use `"wide/itt_girl"` for girl characters.

## 3. Mandatory Shot Card & Self-Grade (Before Code)

Add `card="..."` on each `sb.add_shot(...)` answering: `Purpose | Size+Preset | Continuity`, and grade yourself on **Variety 25% · Storytelling 25% · Execution 20% · Continuity 15% · Composition 15%** (`ShotBuilder` rejects 3 identical presets in a row!).
