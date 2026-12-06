# Three New Minecraft Shorts

All three are new projects built from the repository's `Stage` and `ShotBuilder` pipeline, with separate narration, sound design, sets, and Remotion compositions. Town and Server-Lore received the longer scripts and more detailed visual arcs.

## 1. In This Town — *Every Goodbye Seals a Door*

**Hook:** Every farewell seals the door you leave through, forever.

Eli must leave his sick mother and little sister to fetch medicine from a healer beyond the ridge. His goodbye turns their doorway to stone. He returns with the medicine, but the door stays sealed; Mara has carved a tiny window so their mother can reach through. The ending reframes home as a bond, not an entrance.

**Visual plan:** 24 shots, three isolated lantern-lit sets, oak-pillar wipes, stone-door reveal, a non-looping sad bridge, and an opening-image loop. **Narration:** 333 words.

**Files:** [Concept](in-this-town-every-goodbye-seals-a-door/concept.md) · [Narration](in-this-town-every-goodbye-seals-a-door/narration.md)

## 2. Server-Lore — *The Player Who Built a Free Chest at Spawn*

**Hook:** Rowan restocks a chest marked “TAKE WHAT YOU NEED” every morning, even while the server mocks him.

When a newcomer is trapped behind a griefer's stone wall, the bread, pickaxe, and map in Rowan's chest set a rescue in motion. Rowan's reveal is that someone helped him on his own first day; he had been waiting to repay one stranger, then realized kindness could travel forward. The server builds a permanent welcome shelter together.

**Visual plan:** 26 shots, chest ritual and mockery, a temporary trap set, a compass-led rescue, a bridge/welcome-hub wave build, restrained chat overlays, and a hopeful group finale. **Narration:** 328 words.

**Files:** [Concept](the-player-who-built-a-free-chest-at-spawn/concept.md) · [Narration](the-player-who-built-a-free-chest-at-spawn/narration.md)

## 3. Explainer — *Why Ice Cools Your Drink*

**Hook:** Two equally cold cups behave differently: one has cold water, one has ice.

A side-by-side Minecraft experiment shows heat moving from the drink into the ice. Ice needs additional energy to leave its crystal structure and melt, so it can absorb heat for longer; the scientific term “latent heat of fusion” comes only after the visual proof.

**Visual plan:** 16 shots, bright lab, two clearly labeled cups, gold heat tokens, a smaller post-melt crystal, and a return to the opening test. **Narration:** 181 words.

**Files:** [Concept](why-ice-cools-your-drink/concept.md) · [Narration](why-ice-cools-your-drink/narration.md)

## Build and render status

- Vanilla 1.21.10 textures/models were fetched from the GitHub `minecraft-assets` mirror and extracted locally; the generated `mc-assets/` cache is ignored by Git. Local staging found all three compositions' world and skin assets.
- `preflight.py` passed each new project with **0 failures / 0 warnings**; `npm run check` and `npm run typecheck` passed.
- The three Edge-TTS + full-render workflows were dispatched on the current branch. The Explainer render succeeded: [WhyIceCoolsYourDrink, run 47632132597](https://github.com/Mellow048/kmanincraftghhj22-SafeSmall/actions/runs/47632132597). The In-This-Town and Server-Lore renders were cancelled during the full-film render step: [run 47632132544](https://github.com/Mellow048/kmanincraftghhj22-SafeSmall/actions/runs/47632132544) and [run 47632132554](https://github.com/Mellow048/kmanincraftghhj22-SafeSmall/actions/runs/47632132554). Their setup, TTS, word alignment, mix, and staging steps had passed before cancellation.
- Local smoke thumbnails could not be rendered because the sandbox cannot reach Remotion's Chrome download host. The cancelled Town and Server-Lore jobs have not been restarted.
