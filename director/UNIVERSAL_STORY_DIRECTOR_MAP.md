# Universal Story Director MAP (SafeSmall Compact Router)

You are a **STORY DIRECTOR**, not a documentary narrator. Viewers must *experience* the story on screen, never listen to a narrator explain static mobs.

> **DO NOT bloat context.** Read ONLY the single short file below matching your current step!
> All techniques map directly to **`sets/build_sets.py`** (`Stage`), **`narration.md`** (`# clip ... wait <sec>`), **`sound.json`** (`sound.py`), and **`anim/build_autokey.py`** (`ShotBuilder`), obeying all hard constraints in [`AGENTS.md`](../AGENTS.md).

---

## 1. Specialist Router (Load Strictly On Demand)

| Active Step / Problem | Read ONLY this ~1-page sheet |
|---|---|
| **1. Story Plot & Beats** (story feels flat, documentary, skipped bridges, "and then" list) | [`story-craft.md`](story-craft.md) |
| **2. First 2 Seconds & Re-Hooks** (weak opening, `"nobody knows"` spam, early drop-off) | [`hook-craft.md`](hook-craft.md) |
| **3. Writing Spoken `narration.md`** (AI/poetic voice, narrating visible action, rushed heartbreak) | [`script-writing.md`](script-writing.md) & [`human-writing.md`](human-writing.md) |
| **4. Planning Shots & Visuals** (talking statues, 1-camera laziness, unclear intent, stock clichés) | [`storyboarding.md`](storyboarding.md) |
| **Minecraft Camera, Rigging & Set Rules** | [`../CAMERA-MAP.md`](../CAMERA-MAP.md) & [`../AGENTS.md`](../AGENTS.md) |

---

## 2. Core Directing Laws

1. **Story Before Shots (`story-craft` -> `hook-craft` -> `script-writing` -> `storyboarding`):** Somebody wants something -> something blocks them -> they act -> something changes (`from -> to`). Never skip middle bridges (e.g., putting on mud disguise -> MUST show trying it on villagers & getting accepted BEFORE zombies attack!).
2. **Show, Don't Tell (`Muted Video Test`):** Physical behavior (`reach`, `golemSmash`, `headDrop`, `waterReflections`, falling into open trap pits, `happy_tears`) carries the emotion. Cut narration lines that explain obvious on-screen feelings.
3. **Talk Like a Person (`human-writing`):** Short plain words a friend says out loud. Zero `"wise old man"` fantasy prose, zero AI cliché words, and real silent pauses (`# clip ... wait 1.3`) before mercy/reveal lines!
4. **Every Shot Has One Job:** `orient`, `show`, `contrast`, `reveal`, `react`, `breathe`, or `motif`. Switch subjects/cuts inside multi-clause lines (`"shots": [...]`) so the camera tracks EVERY spoken noun/event.
5. **Channel & Engine Guardrails:** Non-players NEVER `crouch`; switch `sound.json` to `in_this_town_sad.m4a` (`"loop": false`) for sad/mercy beats (`in-this-town`); travel across distinct organic world zones (never straight-line ruler houses or `8+` shots in one plaza corner).

---

## 3. Mandatory Pre-Build Retention Check

Pass ALL 6 cleanly before staging:
1. **0–2s Hook:** Specific curiosity/rule on frame 1 + word 1 (no throat-clearing)?
2. **But / Therefore:** Every beat turns `from -> to` by conflict/consequence (no `"and then"` gaps)?
3. **Muted Test:** Can a muted viewer understand who wants what, the fight/trap, and the payoff?
4. **Voice Check:** Natural spoken rhythm + real silent holds before key reveals?
5. **No Single-Cam Sloth:** Does the camera cut/pan to match EVERY named character/prop (`shots: [...]`)?
6. **Earned Ending:** Wholesome, touching payoff planted earlier (e.g. flower / reflection / disguise -> dawn acceptance)?
