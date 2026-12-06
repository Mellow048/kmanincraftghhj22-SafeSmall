#!/usr/bin/env python3
"""16-shot visual proof of melting energy, with a seamless return to the opening experiment."""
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
    sb = ShotBuilder("explainer")
    lab = {
        "hero": {"at": [-1.6, 0.0, 5.4], "facing": 8, "look": "cam"},
        "colead": {"at": [1.5, 0.0, 5.4], "facing": -8, "look": "hero"},
    }
    model = {
        "hero": {"at": [-1.8, 0.0, 5.3], "facing": 5, "look": "cam"},
        "colead": {"at": [1.8, 0.0, 5.3], "facing": -5, "look": "hero"},
    }
    signs_lab = [
        {"at": [-3.5, 0.0, 2.5], "facing": 0, "text": "COLD WATER", "w": 1.8, "h": 0.7, "post": 1.35, "planks": "block/oak_planks", "lit": [[0, 0.9]]},
        {"at": [3.5, 0.0, 2.5], "facing": 0, "text": "ICE", "w": 1.2, "h": 0.7, "post": 1.35, "planks": "block/quartz_block", "lit": [[0, 0.9]]},
    ]
    signs_model = [
        {"at": [-4.0, 0.0, 3.4], "facing": 0, "text": "LOCKED\nCRYSTAL", "w": 1.8, "h": 0.9, "post": 1.5, "lit": [[0, 0.9]]},
        {"at": [4.0, 0.0, 3.4], "facing": 0, "text": "LIQUID\nWATER", "w": 1.8, "h": 0.9, "post": 1.5, "lit": [[0, 0.9]]},
    ]
    shots = [
        ("01", "scene-a", "two:hero,colead", "three_quarter", lab, {"hero": [{"kind": "talk", "f": 2, "len": 38}, {"kind": "badge", "f": 8, "len": 30, "badge": "?"}], "colead": [{"kind": "present", "f": 14, "len": 22}]}, {"signs": signs_lab}, "Question over two equal cups | 3/4 two-shot | Both experiment stations readable immediately"),
        ("02", "scene-a", "hero", "over_shoulder", lab, {"hero": [{"kind": "point", "f": 10, "len": 20}], "colead": [{"kind": "nod", "f": 18, "n": 1}]}, {"signs": signs_lab, "items": [{"item": "glass_bottle", "from": [-3.5, 1.5, 0.0], "land": [-3.5, 1.1, 0.0], "f": 8, "dur": 8}]}, "Same starting temperature | OTS onto the paired cups | A single bottle represents the control"),
        ("03", "scene-a", "two:hero,colead", "high_angle", lab, {"hero": [{"kind": "present", "f": 8, "len": 24}], "colead": [{"kind": "point", "f": 16, "len": 20}]}, {"signs": signs_lab, "items": [{"item": "snowball", "from": [3.5, 1.6, 0.0], "land": [3.5, 1.0, 0.0], "f": 10, "dur": 8}]}, "Cold water in one, ice in the other | High-angle insert | Make the comparison unmistakable"),
        ("04", "scene-a", "hero", "reaction_closeup", lab, {"hero": [{"kind": "point", "f": 10, "len": 20}], "colead": [{"kind": "expr", "f": 16, "expr": "happy"}]}, {"signs": signs_lab, "items": [{"item": "gold_nugget", "from": [-3.2, 1.2, 0.3], "land": [-2.0, 1.2, 0.3], "f": 8, "dur": 12}, {"item": "gold_nugget", "from": [3.0, 1.2, 0.3], "land": [2.0, 1.2, 0.3], "f": 18, "dur": 12}]}, "Heat flows from warmer drink into colder things | Close reaction | Two matching energy tokens begin moving"),
        ("05", "scene-a", "two:hero,colead", "dolly_zoom", lab, {"hero": [{"kind": "nod", "f": 12, "n": 1}], "colead": [{"kind": "expr", "f": 18, "expr": "worried"}]}, {"signs": signs_lab}, "Both lose heat and cool at first | Vertigo push | Build the expectation before the exception"),
        ("06", "scene-b", "hero", "low_angle", model, {"hero": [{"kind": "doubleTake", "f": 8}, {"kind": "expr", "f": 12, "expr": "shock"}], "colead": [{"kind": "point", "f": 18, "len": 20}]}, {"signs": signs_model}, "Ice has a second job: melting | Reveal through the pillar wipe | Ice crystal is now a stage-sized model"),
        ("07", "scene-b", "two:hero,colead", "wide", model, {"hero": [{"kind": "present", "f": 10, "len": 24}], "colead": [{"kind": "talk", "f": 18, "len": 30}]}, {"signs": signs_model}, "Its molecules are locked together in a crystal | Wide model view | The packed lattice is literal"),
        ("08", "scene-b", "colead", "face_closeup", model, {"colead": [{"kind": "talk", "f": 6, "len": 32}, {"kind": "expr", "f": 10, "expr": "excited"}]}, {"signs": signs_model, "items": [{"item": "gold_nugget", "from": [-1.2, 1.4, 0.0], "land": [-3.4, 1.4, 0.0], "f": 18, "dur": 12}]}, "To become liquid, the crystal needs extra energy | Face close-up | Gold tokens enter the lattice"),
        ("09", "scene-b", "hero", "over_shoulder", model, {"hero": [{"kind": "point", "f": 8, "len": 24}], "colead": [{"kind": "nod", "f": 18, "n": 1}]}, {"signs": signs_model, "items": [{"item": "gold_nugget", "from": [0.0, 1.3, 0.5], "land": [-3.5, 1.4, 0.0], "f": 10, "dur": 20}, {"item": "gold_nugget", "from": [0.0, 1.5, 0.0], "land": [-3.5, 1.5, 0.5], "f": 20, "dur": 20}]}, "That energy comes out of the drink as heat | OTS | Tokens flow from liquid to ice"),
        ("10", "scene-b", "two:hero,colead", "high_angle", model, {"hero": [{"kind": "shrug", "f": 10, "len": 20}], "colead": [{"kind": "present", "f": 18, "len": 20}]}, {"signs": signs_model}, "Cold water needs no melting energy | High angle | Contrast the loose liquid with the lattice"),
        ("11", "scene-c", "hero", "dolly_zoom", model, {"hero": [{"kind": "point", "f": 8, "len": 22}], "colead": [{"kind": "expr", "f": 14, "expr": "happy"}]}, {"signs": signs_model, "items": [{"item": "gold_nugget", "from": [0.0, 1.2, 0.2], "land": [-4.0, 1.4, 0.0], "f": 8, "dur": 18}, {"item": "gold_nugget", "from": [0.0, 1.4, 0.0], "land": [-3.0, 1.4, 1.0], "f": 18, "dur": 18}]}, "The crystal shrinks as heat tokens enter | Push into the reduced ice cluster | Make the melting visible"),
        ("12", "scene-a", "two:hero,colead", "three_quarter", lab, {"hero": [{"kind": "point", "f": 10, "len": 22}], "colead": [{"kind": "expr", "f": 18, "expr": "happy"}]}, {"signs": signs_lab}, "The water cup warms while ice stays cold longer | Matched two-shot | Return to the cup labels"),
        ("13", "scene-a", "colead", "reaction_closeup", lab, {"colead": [{"kind": "talk", "f": 4, "len": 32}, {"kind": "badge", "f": 24, "len": 30, "badge": "!"}]}, {"signs": [{"at": [0.0, 0.0, 3.4], "facing": 0, "text": "LATENT HEAT\nOF FUSION", "w": 2.5, "h": 1.0, "post": 1.65, "lit": [[0, 0.95]]}]}, "Scientists call it latent heat of fusion | Reaction reveal | Put the name on screen, after the proof"),
        ("14", "scene-a", "two:hero,colead", "over_shoulder", lab, {"hero": [{"kind": "present", "f": 8, "len": 22}], "colead": [{"kind": "nod", "f": 18, "n": 1}]}, {"signs": signs_lab}, "Use the trick: add ice, stir, and wait | Return through the oak pillar | Practical advice is the payoff"),
        ("15", "scene-a", "hero", "reaction_closeup", lab, {"hero": [{"kind": "shrug", "f": 12, "len": 20}], "colead": [{"kind": "doubleTake", "f": 18}]}, {"signs": signs_lab, "items": [{"item": "water_bucket", "from": [3.4, 1.0, 0.5], "land": [4.3, 0.15, 0.5], "f": 16, "dur": 8}]}, "Leave room at the top so melting ice cannot spill | Reaction gag | Show the overflow beside the cup"),
        ("16", "scene-a", "two:hero,colead", "three_quarter", lab, {"hero": [{"kind": "talk", "f": 8, "len": 30}, {"kind": "badge", "f": 16, "len": 24, "badge": "?"}], "colead": [{"kind": "wave", "f": 18, "len": 18}]}, {"signs": signs_lab}, "Melting costs energy, so ice keeps cooling longer | Match shot one for the loop | Ask what to test next"),
    ]

    for sid, set_name, subject, shot, figs, acts, raw, card in shots:
        cut = sid in ("06", "11", "12")
        wipe_out = sid in ("05", "10", "11")
        sb.add_shot(
            sid, set_name=set_name, subject=subject, shot=shot,
            cut=cut, wipe_in=cut, wipe_out=wipe_out,
            wipe_az_in=92, wipe_az_out=-92,
            card=f"Purpose={card} | Continuity=the same two-cup experiment anchors the explanation",
            figs=figs, acts=acts, raw=raw,
        )
    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey()
