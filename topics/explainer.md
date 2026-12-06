# Topic Guide: `explainer`

**Channel identity:** Fast, bright, ultra-clear visual explainers (`explainer-clean` shader, crisp `clean-sans` captions, open `+Z` demonstration sets).

## Proven 5-Beat Structure (`why-your-brain-forgets-when-you-enter-a-room`)

1. **Relatable Hook (`01`, Frame 0)**: Immediately pose the everyday "why does this happen?" question with `badge: "?"` and a clear 3D sign (`signs`).
2. **Everyday Confusion (`02`–`04`)**: Act out the problem directly in Minecraft (e.g., forgetting why you walked through a doorway, dropping/placing an item).
3. **Core Mechanism (`05`–`08`)**: Explain the *why* using concrete in-world metaphors (`ROOM 1 SAVE` vs `ROOM 2 NEW`, animated `doors`, `floor_crack` boundary line).
4. **Side-by-Side Test (`09`–`14`)**: Contrast working vs failing case with props (`items`, `redstone_lamp`, `signs`).
5. **Loop Punchline (`15`)**: Return seamlessly to the opening location (`01`) so the final line loops into Frame 0.

## Critical Quality Rule

- **Narrate ONLY what the viewer literally sees on screen.** Never read technical anatomy or muscle/brain-region jargon over unrelated redstone or plain oak blocks! If you explain a trigger, switch, doorway, or memory slot, put physical blocks/signs/doors right there representing that exact concept.
- Keep scenes bright (`sky="day"`, `lamp_on`), uncluttered, `maxCuts: 7`.
- Gold starter template: [templates/explainer_template.py](../templates/explainer_template.py).
- Full reference project: `projects/why-your-brain-forgets-when-you-enter-a-room`.
