#!/usr/bin/env python3
"""24-shot, three-set folktale with deliberate wood-pillar wipes and emotional reverses."""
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
    sb = ShotBuilder("in-this-town")

    A = {
        "hero": {"at": [-2.4, 0.0, 5.6], "facing": 18, "look": "girl"},
        "girl": {"at": [1.0, 0.0, 5.0], "facing": -20, "look": "hero"},
        "mom": {"at": [-0.1, 0.0, 3.5], "facing": 0, "look": "hero"},
    }
    B = {
        "hero": {"at": [-3.0, 0.0, 5.5], "facing": 8, "look": "girl"},
        "girl": {"at": [-5.0, 0.0, 5.3], "facing": -8, "look": "hero"},
        "mom": {"at": [-1.0, 0.0, 5.0], "facing": 0, "look": "hero"},
    }
    B_gate = {
        "hero": {"at": [10.5, 0.0, 5.5], "facing": 5, "look": "girl"},
        "girl": {"at": [8.3, 0.0, 5.3], "facing": -5, "look": "hero"},
        "mom": {"at": [12.6, 0.0, 5.0], "facing": 0, "look": "hero"},
    }
    C_healer = {
        "hero": {"at": [-3.0, 0.0, 5.4], "facing": 5, "look": "cam"},
        "girl": {"at": [6.3, 0.0, 5.2], "facing": -8, "look": "hero"},
        "mom": {"at": [7.8, 0.0, 5.0], "facing": 0, "look": "girl"},
    }
    C_home = {
        "hero": {"at": [4.6, 0.0, 5.5], "facing": -12, "look": "girl"},
        "girl": {"at": [6.7, 0.0, 5.5], "facing": 5, "look": "hero"},
        "mom": {"at": [5.7, 0.0, 3.6], "facing": 0, "look": "girl"},
    }
    C_cross = {
        **C_healer,
        "hero": {"walk": {"via": [[-3.0, 0.0, 5.4], [-5.0, 0.0, 4.8]], "start": 8, "speed": 0.07}, "facing": 5, "look": "cam"},
    }
    door_open = {"doors": [{"at": s["home_door"], "hinge": "-x", "opens": "+z", "open": [[0, 1]]}]}
    door_closed = {"doors": [{"at": s["home_door"], "hinge": "-x", "opens": "+z", "open": [[0, 0], [8, 1], [16, 0]]}]}

    shots = [
        ("01", "scene-a", "hero", "face_closeup", A, {"hero": [{"kind": "talk", "f": 2, "len": 44}, {"kind": "expr", "f": 3, "expr": "worried"}]}, door_open, "Rule lands instantly on Eli | Tight close-up | Girl and mother wait in the warm doorway"),
        ("02", "scene-a", "girl", "reaction_closeup", A, {"girl": [{"kind": "expr", "f": 4, "expr": "sad"}], "mom": [{"kind": "headDrop", "f": 16}]}, door_open, "Show Mara's fear before the journey | Reaction close-up | Same three-person doorway axis"),
        ("03", "scene-a", "hero", "over_shoulder", A, {"hero": [{"kind": "talk", "f": 4, "len": 38}], "girl": [{"kind": "present", "f": 12, "len": 26}]}, {**door_open, "items": [{"item": "bread", "from": [0.4, 1.0, 4.8], "land": [0.4, 0.5, 4.8], "f": 16, "dur": 8}]}, "Packing is a small act of love | OTS on Mara | Bread travels from her hands to Eli"),
        ("04", "scene-a", "two:hero,girl", "three_quarter", A, {"girl": [{"kind": "point", "f": 12, "len": 20}], "hero": [{"kind": "headShake", "f": 20}]}, door_open, "The impossible promise | Medium two-shot | The open threshold separates them"),
        ("05", "scene-a", "mom", "low_angle", A, {"mom": [{"kind": "talk", "f": 4, "len": 28}, {"kind": "expr", "f": 5, "expr": "worried"}], "hero": [{"kind": "lookCam", "f": 22}]}, door_open, "Mom gives permission to go | Gentle low angle | Lantern makes her fragile, not villainous"),
        ("06", "scene-a", "hero", "dolly_zoom", A, {"hero": [{"kind": "expr", "f": 4, "expr": "sad"}, {"kind": "wave", "f": 18, "len": 18}], "girl": [{"kind": "wave", "f": 20, "len": 18}]}, door_open, "Mom's permission holds the threshold open | Warm close-up | Last breath before the irreversible word; wipe out right"),

        ("07", "scene-b", "hero", "low_angle", B, {"hero": [{"kind": "doubleTake", "f": 6}, {"kind": "expr", "f": 8, "expr": "shock"}]}, {"blockfx": [{"from": [-6, -1, 4], "to": [-2, -1, 6], "taps": [8], "glassy": 16, "stagger": 2}], "outlines": [{"from": [-6, -1, 4], "to": [-2, -1, 6], "color": "#83d9ff", "f": 8, "width": 0.04}]},  "The wall replaces the door | Low angle | Wipe in from the same oak pillar"),
        ("08", "scene-b", "girl", "lead_front", B, {"girl": [{"kind": "crouch", "f": 8, "len": 24}, {"kind": "expr", "f": 10, "expr": "sad"}], "hero": [{"kind": "headDrop", "f": 18}]}, {}, "Mara runs after him and hits stone | Lead-front | Her hands meet the new wall"),
        ("09", "scene-b", "hero", "reaction_closeup", B, {"hero": [{"kind": "expr", "f": 4, "expr": "worried"}], "girl": [{"kind": "punch", "f": 12, "target": [-1.5, 1.0, 5.3], "len": 12}]}, {"outlines": [{"from": [-2, -1, 4], "to": [0, -1, 5], "color": "#a6dfff", "f": 10, "width": 0.035}]}, "Every knock reaches Eli | Reaction close-up | Sound and face carry the distance"),
        ("10", "scene-b", "hero", "over_shoulder", B, {"hero": [{"kind": "lookUp", "f": 12}, {"kind": "expr", "f": 18, "expr": "worried"}]}, {"signs": [{"at": [4.5, 0.0, 1.8], "facing": 0, "text": "HEALER\nRIDGE", "w": 1.6, "h": 0.8, "post": 1.8, "planks": "block/oak_planks", "lit": [[0, 0.9]]}]}, "The healer's last lantern is almost out | OTS toward the ridge | Clear directional choice"),
        ("11", "scene-b", "two:hero,girl", "high_angle", B_gate, {"hero": [{"kind": "shrug", "f": 12, "len": 20}], "girl": [{"kind": "point", "f": 18, "target": [10.5, 1.0, 5.5], "len": 16}]}, {}, "The whole town watches | High angle | Tiny siblings at the gate, no crowd wall"),
        ("12", "scene-b", "girl", "face_closeup", B_gate, {"girl": [{"kind": "present", "f": 8, "len": 22}, {"kind": "expr", "f": 10, "expr": "worried"}]}, {"items": [{"item": "glass_bottle", "from": [8.2, 1.4, 5.0], "land": [8.2, 0.9, 5.0], "f": 10, "dur": 8}]},  "The empty medicine bottle is her proof | Face close-up | Object catches the gate light"),
        ("13", "scene-b", "mom", "reaction_closeup", B_gate, {"mom": [{"kind": "wave", "f": 12, "len": 22}, {"kind": "expr", "f": 14, "expr": "sad"}], "hero": [{"kind": "doubleTake", "f": 20}]}, {}, "Mom tells him to go without words | Reaction close-up | A trembling hand changes the choice"),
        ("14", "scene-b", "two:hero,mom", "dutch", B_gate, {"hero": [{"kind": "expr", "f": 6, "expr": "sad"}], "mom": [{"kind": "nod", "f": 18, "n": 1}]}, {}, "The truth lands: she wants him to go | Dutch tension resolves | Hold eye line"),
        ("15", "scene-b", "hero", "three_quarter", B_gate, {"girl": [{"kind": "reach", "f": 10, "target": [10.5, 0.9, 5.5], "len": 16}], "hero": [{"kind": "reach", "f": 14, "target": [8.3, 0.8, 5.3], "len": 16}]}, {"items": [{"item": "tripwire_hook", "from": [9.2, 1.2, 5.3], "land": [9.2, 0.8, 5.3], "f": 14, "dur": 8}]},  "Mara gives Eli their brass key | Three-quarter insert | End the gate scene on a shared object"),

        ("16", "scene-c", "girl", "over_shoulder", C_healer, {"girl": [{"kind": "talk", "f": 4, "len": 34}], "hero": [{"kind": "nod", "f": 18, "n": 1}]}, {}, "Her key opens a different door | OTS memory on Mara | Begin the quiet emotional bridge"),
        ("17", "scene-c", "hero", "follow_rear", C_cross, {"hero": [{"kind": "expr", "f": 12, "expr": "worried"}]},  {}, "Eli crosses the ridge alone | Follow-rear | Bread and key remain visible in his hands"),
        ("18", "scene-c", "hero", "dutch", C_healer, {"hero": [{"kind": "knock", "f": 12, "len": 18}]}, {"doors": [{"at": s["healer_door"], "hinge": "-x", "opens": "+z", "open": [[0, 0], [28, 1]]}]}, "He knocks through the last fading light | Dutch close shot | Healer door opens near blackout"),
        ("19", "scene-c", "hero", "low_angle", C_healer, {"hero": [{"kind": "present", "f": 12, "len": 24}, {"kind": "expr", "f": 16, "expr": "relief"}]}, {"items": [{"item": "potion", "from": [-2.8, 1.4, 5.1], "land": [-2.8, 0.9, 5.1], "f": 18, "dur": 9}]}, "The key buys medicine, not a miracle | Low angle | The potion is a small, concrete win"),
        ("20", "scene-c", "hero", "high_angle", C_home, {"hero": [{"kind": "expr", "f": 8, "expr": "sad"}], "girl": [{"kind": "headDrop", "f": 16}]}, {}, "Home still has no door | High angle | Return to the stone facade without undoing the rule"),
        ("21", "scene-c", "girl", "three_quarter", C_home, {"girl": [{"kind": "present", "f": 8, "len": 20}, {"kind": "expr", "f": 18, "expr": "determined"}]},  {"items": [{"item": "stone_pickaxe", "from": [6.2, 1.0, 5.2], "land": [6.2, 0.7, 5.2], "f": 16, "dur": 8}]}, "Mara cuts a window, not a new door | Three-quarter | Her solution respects the loss"),
        ("22", "scene-c", "mom", "reaction_closeup", C_home, {"mom": [{"kind": "wave", "f": 10, "len": 22}, {"kind": "expr", "f": 12, "expr": "happy"}], "hero": [{"kind": "lookUp", "f": 20}]},  {}, "Mom is awake and reaches through the window | Intimate reaction | Medicine has done its work"),
        ("23", "scene-c", "two:hero,girl", "dolly_zoom", C_home, {"hero": [{"kind": "expr", "f": 4, "expr": "happy"}], "girl": [{"kind": "expr", "f": 8, "expr": "happy"}]}, {"signs": [{"at": [5.5, 0.0, 2.4], "facing": 0, "text": "HOME", "w": 1.4, "h": 0.65, "post": 1.4, "planks": "block/oak_planks", "lit": [[0, 0.95]]}]}, "The old doorway stays sealed, but the family is home | Dolly push | Wipe to the first lantern"),
        ("24", "scene-a", "hero", "face_closeup", A, {"hero": [{"kind": "lookCam", "f": 4}, {"kind": "talk", "f": 10, "len": 28}], "girl": [{"kind": "wave", "f": 12, "len": 18}]}, door_open, "Match the opening lantern image for a seamless loop | Close-up | Leave the question hanging"),
    ]

    for sid, set_name, subject, shot, figs, acts, raw, card in shots:
        cut = sid in ("07", "16", "24")
        wipe_in = cut
        wipe_out = sid in ("06", "15", "23")
        sb.add_shot(
            sid, set_name=set_name, subject=subject, shot=shot,
            cut=cut, wipe_in=wipe_in, wipe_out=wipe_out,
            wipe_az_in=92, wipe_az_out=-92,
            card=f"Purpose={card} | Continuity={set_name} story-axis maintained",
            figs=figs, acts=acts, raw=raw,
        )
    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey()
