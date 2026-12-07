# Script Writing — Spoken Rhythm, Pauses & Visual Gaps

Write for the **ear and eye**, not as an essay. Every spoken cue in `narration.md` corresponds 1:1 with a shot (`[01]..[NN]`) where visuals do half the work.

## Non-Negotiable Floor
1. **Do NOT narrate what the viewer clearly sees.** Bad: *"I felt sad looking down at my green zombie reflection while crying."* Good: *"In the reflection, their faces were smooth and clean, while mine was ugly mossy green."* Let `headGrab` + `shock` + `waterReflections` show the panic!
2. **One clause -> one real visual change (`"shots": [...]`).** If a sentence names 2 things (`"the zombies chased me toward a pit, so I closed the trapdoor"`), split the camera into 2–3 tight sub-shots (`chase -> zombies falling into open pit -> kid slamming trapdoor shut`)!
3. **Budget silences on emotional turns (`# clip ... wait <sec>`):**
   ```
   [29] I closed my eyes.
   # clip 10-mercy wait 1.3
   [30] Nothing happened?
   ```
   Use rapid `0.08–0.12s` gaps for chases/action; inject deliberate **`0.8–1.4s` silence** before mercy, shock, or tears so the viewer *feels* the suspense.
4. **One idea per line (~150–175 wpm Shorts cadence).** No parenthetical clauses, no hyphenated words (breaks alignment -> write spaces).
5. **Short earned CTA AFTER the story payoff.** Put like/subscribe in the golden sunrise finale, never before the climax resolves.
