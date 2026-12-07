# Topic Guide: `server-lore`

**Channel identity:** Heartfelt SMP storytelling with curiosity hooks, misunderstanding/bullying, a quiet selfless truth, and a team comeback.

## Proven 5-Beat Structure (`the-player-who-boxed-everyone-in`)

1. **Curiosity Habit Hook (`01`–`03`)**: Hero (`wide/server_hero`) does one baffling, silent Minecraft habit (e.g., boxing bases, piling cobblestone, never speaking in `chatHud`).
2. **Server Mockery (`04`–`08`)**: Antagonist (`wide/server_griefer`) and players mock Hero (`expr: "laugh"`, `point`, `up_happy.m4a`).
3. **Sad Truth Reveal (`09`–`18`)**: Switch BGM in `sound.json` to `assets/music/up_sad.m4a`. Show what Hero was secretly protecting (`signs`, `items`, sacrifice).
4. **Dramatic Build / Save (`19`–`22`)**: Brief silence (`mood: "none"`) right before danger hits -> animate structure rising fast via `raw.waves`!
5. **Comeback Finale (`23`–`end`)**: Switch back to `assets/music/up_happy.m4a`. Owner (`wide/server_owner`) welcomes Hero back; teammates crouch hello in a neat row (`crouch`, `thumbsUp`, `chatHud` `"welcome home <3"`).

## Hard Technical Specs & Visual Value

- **Expand SMP Storytelling with Built-In Minecraft UI (`CHEATSHEET.md` §4 & [STORYTELLING-MAP.md](../STORYTELLING-MAP.md)):** Pair `chatHud`, `crouch` (**players only**, never mobs!), and `badge` (`"!"`, `"heart"`) with contextual `raw.actionBar` warnings (*"Spawn is protected."*), `raw.hud` counters (`BLOCKS LEFT`, `3:00 AM`), or `raw.chickHud` (`hearts` draining / empty `inventory` / `timer`) **whenever the scene calls for it**! Never cut blindly between idle talking heads, never reuse 1 spot over & over (`2–3 max`, depends on the scene), and never pop/teleport actors on camera!
- **Length & Voice**: `65–110s` (`~220–320` words). Simple `So / But / And / Because` pacing + story-tied CTA. Use `thumbnail.py --layout split` for 2-panel thumbnail.
- Shader: `"server-shaders"`, `maxCuts: 6`, `smp-pixel` yellow-accent captions (`#ffd84d`).
- Gold starter template: [templates/server_lore_template.py](../templates/server_lore_template.py).
- Full reference project: `projects/the-player-who-boxed-everyone-in`.
