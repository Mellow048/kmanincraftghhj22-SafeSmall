#!/usr/bin/env python3
"""26-shot SMP character story: quiet kindness, a real rescue, then a communal build."""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from safecraft import ShotBuilder


def build_autokey(proj_dir: Path = PROJ) -> None:
    s = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("server-lore")
    near = {
        "hero": {"at": [-1.4, 0.0, 5.4], "facing": 8, "look": "cam"},
        "owner": {"at": [1.4, 0.0, 5.4], "facing": -12, "look": "hero"},
        "griefer": {"at": [3.4, 0.0, 5.4], "facing": -8, "look": "hero"},
        "friend": {"at": [-3.2, 0.0, 5.3], "facing": 10, "look": "hero"},
    }
    forest = {
        "hero": {"at": [12.2, 0.0, 5.4], "facing": 8, "look": "friend"},
        "owner": {"at": [13.8, 0.0, 5.4], "facing": -8, "look": "hero"},
        "griefer": {"at": [14.2, 0.0, 5.4], "facing": -8, "look": "friend"},
        "friend": {"at": [18.5, 0.0, 5.4], "facing": 8, "look": "hero"},
    }
    home = {
        "hero": {"at": [-1.4, 0.0, 5.4], "facing": 4, "look": "cam"},
        "owner": {"at": [1.4, 0.0, 5.4], "facing": -8, "look": "hero"},
        "griefer": {"at": [3.4, 0.0, 5.4], "facing": 0, "look": "hero"},
        "friend": {"at": [-3.2, 0.0, 5.3], "facing": 0, "look": "hero"},
    }
    chest_closed = [{"at": s["chest"], "facing": "south"}]
    chest_open = [{"at": s["chest"], "facing": "south", "open": [[0, 0], [16, 1], [52, 1], [66, 0]]}]
    chest_trash = [{"at": s["chest"], "facing": "south", "open": [[0, 0], [12, 1], [44, 1], [58, 0]]}]
    spawn_sign = [{"at": [0.4, 0.0, 2.1], "facing": 0, "text": "TAKE WHAT\nYOU NEED", "w": 2.1, "h": 1.0, "post": 1.55, "lit": [[0, 0.9]]}]
    insult_sign = [{"at": [0.4, 0.0, 2.1], "facing": 0, "text": "FREE LOOT?\nLOL", "w": 1.9, "h": 0.9, "post": 1.5, "appear": 8, "lit": [[8, 0.95]]}]
    safe_sign = [{"at": [1.0, 0.0, 2.8], "facing": 0, "text": "FREE START\nTAKE ONE", "w": 1.9, "h": 0.9, "post": 1.7, "lit": [[0, 0.65], [24, 1.0]]}]

    waves = [{"cells": [
        [-2, 1, -3, 8], [4, 1, -3, 12], [-2, 2, -3, 16], [4, 2, -3, 20],
        [-1, 3, -3, 24], [0, 3, -3, 28], [1, 3, -3, 32], [2, 3, -3, 36],
        [14, -1, 4, 42], [15, -1, 4, 46], [16, -1, 4, 50], [17, -1, 4, 54],
        [14, -1, 5, 58], [15, -1, 5, 62], [16, -1, 5, 66], [17, -1, 5, 70],
        [14, -1, 6, 74], [15, -1, 6, 78], [16, -1, 6, 82], [17, -1, 6, 86],
    ], "from": "air", "to": "fort"}]

    shots = [
        ("01", "main", "hero", "three_quarter", near, {"hero": [{"kind": "place", "f": 10}, {"kind": "expr", "f": 16, "expr": "happy"}]}, {"chests": chest_closed, "signs": spawn_sign}, "A new chest appears at spawn every morning | 3/4 reveal | Frame the sign and Rowan together"),
        ("02", "main", "griefer", "low_angle", near, {"griefer": [{"kind": "expr", "f": 8, "expr": "excited"}, {"kind": "point", "f": 18, "len": 22}], "hero": [{"kind": "expr", "f": 20, "expr": "worried"}]}, {"chests": chest_closed, "signs": insult_sign, "chatHud": {"lines": [{"f": 8, "sender": "Griefer", "senderColor": "#ff5555", "text": "begging for scraps lol"}]}}, "They mistake kindness for attention | Low angle on the mocker | Keep Rowan visibly small"),
        ("03", "main", "hero", "over_shoulder", near, {"hero": [{"kind": "headShake", "f": 8}], "owner": [{"kind": "shrug", "f": 16}]}, {"chests": chest_closed, "signs": spawn_sign}, "He never takes from the chest | OTS over the owner | Broken pickaxe makes the cost literal"),
        ("04", "main", "two:hero,griefer", "dutch", near, {"griefer": [{"kind": "punch", "f": 10, "len": 20}], "hero": [{"kind": "expr", "f": 12, "expr": "sad"}]}, {"chests": chest_trash, "items": [{"item": "iron_ingot", "from": [0.2, 1.3, 4.2], "land": [0.8, 0.2, 4.6], "f": 18, "dur": 9}]}, "The chest is kicked open and emptied | Dutch tilt | One ingot clatters into the dirt"),
        ("05", "main", "hero", "follow_rear", near, {"hero": [{"kind": "place", "f": 12}, {"kind": "crouch", "f": 20, "len": 20}]}, {"chests": chest_closed, "items": [{"item": "bread", "from": [-1.4, 1.0, 5.4], "land": [0.5, 0.45, 4.0], "f": 16, "dur": 10}, {"item": "wooden_pickaxe", "from": [-1.4, 1.2, 5.4], "land": [0.8, 0.45, 4.0], "f": 24, "dur": 10}]}, "At night Rowan fills it again | Follow-rear | Starter gear moves from his own hands"),
        ("06", "main", "owner", "reaction_closeup", near, {"owner": [{"kind": "talk", "f": 4, "len": 34}, {"kind": "expr", "f": 8, "expr": "angry"}], "hero": [{"kind": "headDrop", "f": 16}]}, {"chests": chest_closed}, "The owner tells him to stop wasting iron | Reaction close-up | Rowan absorbs the warning"),
        ("07", "main", "hero", "three_quarter", near, {"hero": [{"kind": "place", "f": 8}, {"kind": "expr", "f": 16, "expr": "neutral"}]}, {"chests": chest_closed, "signs": spawn_sign, "items": [{"item": "torch", "from": [-1.4, 1.0, 5.4], "land": [-1.4, 0.7, 4.2], "f": 20, "dur": 8}]}, "He leaves one torch and goes back to mining | Quiet medium shot | A small repeated ritual"),
        ("08", "main", "hero", "dolly_zoom", near, {"hero": [{"kind": "lookUp", "f": 14}, {"kind": "expr", "f": 18, "expr": "worried"}]}, {"chests": chest_closed, "signs": spawn_sign}, "Nobody knows who he is waiting for | Dolly zoom | Let the unanswered habit breathe"),
        ("09", "main", "friend", "lead_front", near, {"friend": [{"kind": "spawn", "f": 0}, {"kind": "doubleTake", "f": 10}], "hero": [{"kind": "wave", "f": 16, "len": 20}]}, {"chests": chest_closed, "signs": spawn_sign, "chatHud": {"lines": [{"f": 4, "text": "Aster joined the game", "color": "#55ffff"}]}}, "A new player appears in the rain | Lead-front | First login, empty hands, no welcome chat"),
        ("10", "main", "two:hero,friend", "over_shoulder", near, {"hero": [{"kind": "present", "f": 8, "len": 26}], "friend": [{"kind": "expr", "f": 12, "expr": "worried"}]}, {"chests": chest_open, "signs": spawn_sign}, "Rowan opens the chest instead of typing | OTS | A quiet invitation beats a speech"),
        ("11", "main", "friend", "high_angle", near, {"friend": [{"kind": "headDrop", "f": 12}, {"kind": "expr", "f": 18, "expr": "happy"}]}, {"chests": chest_open, "items": [{"item": "bread", "from": [0.1, 1.2, 4.0], "land": [0.1, 0.55, 4.0], "f": 8, "dur": 7}, {"item": "wooden_pickaxe", "from": [0.5, 1.3, 4.0], "land": [0.5, 0.55, 4.0], "f": 16, "dur": 7}, {"item": "map", "from": [0.9, 1.2, 4.0], "land": [0.9, 0.55, 4.0], "f": 24, "dur": 7}], "signs": [{"at": [0.4, 0.0, 2.1], "facing": 0, "text": "SAFE PATH\nNORTH", "w": 1.9, "h": 0.9, "post": 1.5, "lit": [[0, 0.9]]}]}, "Bread, pickaxe, map | High insert | The contents answer what a stranger needs first"),
        ("12", "main", "friend", "follow_rear", forest, {"friend": [{"kind": "crouchRun", "f": 4, "len": 40}], "hero": [{"kind": "point", "f": 14, "len": 20}]}, {}, "The map leads into the dark forest | Follow-rear | The path looks unsafe but readable"),
        ("13", "trap", "friend", "high_angle", forest, {"friend": [{"kind": "doubleTake", "f": 8}, {"kind": "expr", "f": 12, "expr": "shock"}], "griefer": [{"kind": "place", "f": 10}]}, {"waves": [{"cells": [[16, 0, 4, 8], [16, 1, 4, 12], [16, 2, 4, 16], [16, 0, 5, 20], [16, 1, 5, 24], [16, 2, 5, 28], [16, 0, 6, 32], [16, 1, 6, 36], [16, 2, 6, 40]], "from": "air", "to": "trap"}]},  "The griefer blocks the path with stone | High angle | The new player is cut off at the ravine"),
        ("14", "trap", "hero", "face_closeup", forest, {"hero": [{"kind": "talk", "f": 4, "len": 34}, {"kind": "expr", "f": 9, "expr": "angry"}]}, {"chatHud": {"lines": [{"f": 8, "sender": "Rowan", "senderColor": "#55ff55", "text": "I know that path."}]}}, "Rowan finally speaks | Face close-up | He recognizes the danger because he was lost there too"),
        ("15", "trap", "two:hero,owner", "lead_front", forest, {"hero": [{"kind": "swing", "f": 8}, {"kind": "expr", "f": 14, "expr": "angry"}], "owner": [{"kind": "crouchRun", "f": 12, "len": 28}]}, {"items": [{"item": "iron_sword", "from": [12.2, 1.0, 5.4], "land": [15.0, 0.9, 5.4], "f": 20, "dur": 10}]}, "He charges in with his last sword | Lead-front | The owner follows, reversing the earlier rejection"),
        ("16", "trap", "hero", "over_shoulder", forest, {"hero": [{"kind": "present", "f": 10, "len": 24}], "friend": [{"kind": "expr", "f": 16, "expr": "shock"}]}, {"items": [{"item": "compass", "from": [12.3, 1.2, 5.4], "land": [18.5, 0.9, 5.4], "f": 18, "dur": 10}]}, "His old compass points them home | OTS insert | The chest's true gift is a safe direction"),
        ("17", "trap", "two:hero,friend", "dutch", forest, {"hero": [{"kind": "attack", "f": 10}, {"kind": "expr", "f": 14, "expr": "worried"}], "friend": [{"kind": "crouch", "f": 12, "len": 24}], "griefer": [{"kind": "expr", "f": 16, "expr": "angry"}]}, {}, "They find Aster cornered beside the gap | Dutch pressure | The villain is in frame, not abstract"),
        ("18", "trap", "two:hero,owner", "low_angle", forest, {"owner": [{"kind": "place", "f": 10, "len": 22}], "hero": [{"kind": "present", "f": 18, "len": 20}]}, {"waves": [{"cells": [[16, 0, 4, 4], [16, 1, 4, 8], [16, 2, 4, 12], [16, 0, 5, 16], [16, 1, 5, 20], [16, 2, 5, 24], [16, 0, 6, 28], [16, 1, 6, 32], [16, 2, 6, 36], [14, -1, 4, 42], [15, -1, 4, 46], [16, -1, 4, 50], [17, -1, 4, 54], [14, -1, 5, 58], [15, -1, 5, 62], [16, -1, 5, 66], [17, -1, 5, 70], [14, -1, 6, 74], [15, -1, 6, 78], [16, -1, 6, 82], [17, -1, 6, 86]], "from": "trap", "to": "fort"}]}, "The owner lays a bridge across the gap | Low angle | Blocks become a literal route back"),
        ("19", "trap", "griefer", "reaction_closeup", forest, {"griefer": [{"kind": "headDrop", "f": 8}, {"kind": "crouchRun", "f": 16, "len": 28}], "hero": [{"kind": "expr", "f": 18, "expr": "happy"}]}, {}, "The griefer sees the whole server coming and runs | Reaction close-up | No punishment speech, just changed power"),
        ("20", "trap", "hero", "three_quarter", home, {"hero": [{"kind": "talk", "f": 4, "len": 36}], "owner": [{"kind": "expr", "f": 18, "expr": "worried"}]}, {"chests": chest_open, "signs": spawn_sign}, "Back at spawn, Rowan explains the chests | Medium close | Turn the rescue into the emotional reveal"),
        ("21", "trap", "owner", "reaction_closeup", home, {"owner": [{"kind": "expr", "f": 8, "expr": "sad"}], "hero": [{"kind": "headDrop", "f": 16}]}, {"chatHud": {"lines": [{"f": 6, "text": "A stranger left bread and a map."}]}}, "His first day, someone left him bread and a map | Reaction | Show how little it took to matter"),
        ("22", "trap", "hero", "dolly_zoom", home, {"hero": [{"kind": "doubleTake", "f": 8}, {"kind": "expr", "f": 16, "expr": "happy"}]}, {"chests": chest_open, "signs": spawn_sign}, "He waited to repay one stranger until the kindness clicked | Dolly zoom | A gift can travel forward"),
        ("23", "fort", "two:hero,owner", "macro_spectacle", home, {"hero": [{"kind": "place", "f": 12}], "owner": [{"kind": "place", "f": 20}], "friend": [{"kind": "wave", "f": 26, "len": 18}]}, {"waves": waves, "signs": safe_sign, "chests": chest_open}, "The server builds a safe shelter together | Wide reveal | Cut to fort; wave in its bridge and roof"),
        ("24", "fort", "two:hero,friend", "over_shoulder", home, {"friend": [{"kind": "talk", "f": 8, "len": 30}, {"kind": "expr", "f": 14, "expr": "worried"}], "hero": [{"kind": "nod", "f": 20}]}, {"signs": safe_sign, "chatHud": {"lines": [{"f": 10, "sender": "Aster", "senderColor": "#55ffff", "text": "I thought nobody wanted me here."}]}}, "Aster admits they expected to be unwanted | OTS | Center the newest player, not the builders"),
        ("25", "fort", "owner", "low_angle", home, {"owner": [{"kind": "talk", "f": 6, "len": 30}, {"kind": "thumbsUp", "f": 20, "len": 22}], "friend": [{"kind": "expr", "f": 16, "expr": "happy"}]}, {"signs": safe_sign, "chatHud": {"lines": [{"f": 8, "sender": "Owner", "senderColor": "#ffd84d", "text": "You belong here. Stay."}]}}, "The owner says the welcome Rowan once needed | Low angle turns into warmth | Hold the team behind him"),
        ("26", "fort", "two:hero,friend", "wide", home, {"hero": [{"kind": "crouch", "f": 10, "len": 26, "n": 2}], "friend": [{"kind": "crouch", "f": 12, "len": 26, "n": 2}], "owner": [{"kind": "crouch", "f": 14, "len": 24, "n": 2}]}, {"signs": safe_sign, "chests": chest_open, "chatHud": {"lines": [{"f": 12, "text": "Take what you need. Stay."}]}}, "Every login finds the free chest now | Wide group frame | Loop on Rowan's simple sign"),
    ]

    for sid, set_name, subject, shot, figs, acts, raw, card in shots:
        sb.add_shot(
            sid, set_name=set_name, subject=subject, shot=shot,
            cut=(sid in ("12", "13", "23")),
            card=f"Purpose={card} | Continuity={set_name} route and social roles stay legible",
            figs=figs, acts=acts, raw=raw,
        )
    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey()
