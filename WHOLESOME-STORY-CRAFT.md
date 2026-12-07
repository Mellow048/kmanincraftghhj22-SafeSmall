# Wholesome Story Craft — Owner Directing & Story Standard

> **Learned directly from the owner (`2026-12-07`):** Always craft stories that are **touching, wholesome, emotionally honest, and end with a genuinely good ending** — never dry documentaries, wise-old-man prose, skipped payoffs, or filler spam.

## 6-Beat Owner Story Architecture

1. **`0–2s` Natural Hook:** *"In this town, I was hated by others."* Speak naturally — NEVER spam `"nobody knows why..."`.
2. **`2–14s` Visual Contrast & Rejection:** Walking down a curving lane (NEVER a straight ruler strip!), Golem gifts poppies -> stops & studies hero -> hero looks down intimidated -> Golem skips him for another kid.
3. **Active Trying, Water Reflection & False-Hope Acceptance (`14–48s`):**
   - Copying kids at normal walk speed, carrying bread, peering into water well with real `raw.waterReflections`!
   - Jumping into pig-farm mud (`mudTints` skin coat) -> **actually walking back to town and getting accepted & handed a flower by the Golem!** (Never jump straight from mud -> zombie battle!)
4. **Real Fight, Visible Trap & Sad Music Flow (`48–82s`):**
   - Golem physically fights with `golemSmash` and cracks progressively before collapsing under overwhelming zombies.
   - Kid lures zombies out and **visibly drops them into an open forest pit** before slamming `oak_trapdoor` shut!
   - **Cue `assets/music/in_this_town_sad.m4a` (`"loop": false`) as the injured Golem rises** and keep that heartfelt track flowing cleanly through the ending without jarring back to bouncy music.
5. **Rain Reveal + Real Silent Breath (`82–104s`):** Rain washes mud off -> hero closes eyes -> **`# clip ... wait 1.3` genuine silence** -> *"Nothing happened?"* -> sees Golem offering flower -> **`happy_tears`**! ([`HOW-TO-WRITE-A-SCRIPT.md`](HOW-TO-WRITE-A-SCRIPT.md))
6. **Sunrise Triumph (`104s+`):** Cottages open their doors at sunrise -> villagers watch Golem stride home carrying the joyful kid on its shoulder (`ride` + `side`).
