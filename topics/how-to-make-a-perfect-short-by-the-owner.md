# How to Make a Perfect Short (By the Owner)

*(Text digest synced from Dense repo `topics/in-this-town/reference/how-to-make-a-perfect-short-by-the-owner/HOW-TO-MAKE-A-PERFECT-SHORT-BY-THE-OWNER.md` — full MP4 + thumbnail + complete project source live in `kmanincraftghhj22`.)*

> **"Now this is what I call a perfect short!"** — Owner's final verdict on *In This Town, Everyone Gets a Flower Except Me* (`118.97s`, `1080x1920`, `30 fps`, `3569` frames).

---

## Part 1: What the Owner HATED (Zero-Tolerance Ban List)

1. **Documentary / "Wise Old Man" AI Narration (`0/10`):** Formal prose and philosophical analogies destroy emotional pacing. Write like a real person talking out loud (`"I closed my eyes."` -> `2.0s` silence -> `"Nothing happened?"` -> `"This is the first time I felt loved without putting a mask on. I finally belong."`).
2. **"Tell, Don't Show" + Bare Outline Execution:** Never leave narrated actions invisible (`trapping zombies`, `water reflection`, `fighting golem`) or rely on minimal prompt bullets. Invent rich intermediate visual acting and show every claimed action on screen.
3. **Static 1-Camera Comfort + Sideways Staring:** Never hold one camera while narrating someone else, and always orient characters toward who they look at (`look: "partner"`), not sideways into empty space.
4. **Motion/Camera Mismatch & Stiff Staging:** Never whip-pan past frozen mobs (`golem` standing still taking hits, static pigs for `3s`). Keep foreground acting kinetic (`bounce`, splashes, progressive golem crack states).
5. **Abrupt `"Wait."` Starters + TTS Tone/Volume Shifts:** Ban loud jarring `"Wait."` clip openers + sudden SFX hits; normalize active-speech RMS across concatenated `edge-tts` clips (`scripts/narration.py`).
6. **Continuity, Physics & Collision Bugs:**
   - Never reference unseen gear (`"I forgot my helmet at home"` when no helmet was ever worn).
   - Never turn mud tint brown mid-air *before* impact (`autokey.py` resolves `@word` keys inside `mudTints`).
   - Never apply skydiving `"rise"` spin to grounded mobs (`scripts/preflight.py` warns on `"rise"`).
   - Never route `cam_overrides` through an actor's body or behind walls (`0:06–0:08` `Shot 03` `azimuth` bug) — verify start, mid, AND end frames (`> 1.2m` actor clearance).
   - Never build villages as straight 1D rows — use realistic asymmetric clusters.
7. **CTA Spam Ruining Emotional Payoffs:** Keep `in_this_town_sad.m4a` through the climax (`from: "25"`), remove `"Like and subscribe"` + `"ding"` interruptions, let the final line land cleanly, and fade gently to black (`fadeBlack`).

---

## Part 2: What the Owner LOVED (The Winning Blueprint)

1. **Immediate Visual Hook (`01–04`):** Outsider pain visible from Frame 0 — villagers receiving flowers while the hopeful baby zombie villager gets rejected.
2. **Green-to-Mud Comedic Beat (`12–14`):** Pig pen gate open, bouncing pigs splashing mud -> kid stays **100% green mid-leap**, turning brown right on impact (`@scooped + 2 -> @scooped + 7`).
3. **1st-Person POV Eyelids + `2.0s` Silence (`Shot 29`):** Hide kid on `@nowhere`, tilt POV from wet ground UP to full towering cracked golem + glowing eyes + poppy (`fov 68->58`), close realistic `eyelids` (`McShort.tsx`), hold **`2.0` seconds pure silence**, then whisper `"Nothing happened?"`.
4. **Behind-Golem Joyful Homecoming + Fade to Black (`Shots 35–36`):** `follow_rear` (`azimuth 160->168`) as happy green kid rides golem's shoulder back into sunrise town while villagers & kids visibly jump with joy in the open left/right portrait lanes (`z = 1.15..1.35`), finishing the final line cleanly before fading to black (`fadeBlack`).
