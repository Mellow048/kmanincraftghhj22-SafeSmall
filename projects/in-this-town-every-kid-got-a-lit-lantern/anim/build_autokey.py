#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-every-kid-got-a-lit-lantern`.

Story: a baby skeleton kid's cracked lantern never lights. The golem patches it with clay
(false hope), then the kid gives his lit lantern to two lost kids in zombie woods and guides
them home in the dark. The golem relights him; next dusk he lights every kid's lantern.
One narration line = one shot. Town geography in one set family: lane (west) -> gate (centre)
-> woods (east), as town-dusk and town-night variants. Cuts only at 11, 22, 24 (topic budget 3).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402

CAST = {
    "kid": {"mob": "skeleton", "baby": True, "h": 1.0},
    "vkid1": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "vkid2": {"mob": "villager", "overlays": ["type/plains"], "baby": True, "h": 1.0},
    "golem": {"mob": "iron_golem", "h": 2.7},
    "golem-low": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_low"], "h": 2.7},
    "golem-med": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_medium"], "h": 2.7},
    "golem-high": {"mob": "iron_golem", "overlays": ["entity/iron_golem/iron_golem_crackiness_high"], "h": 2.7},
    "baker": {"mob": "villager", "overlays": ["type/plains", "profession/farmer"], "h": 1.95},
    "cleric": {"mob": "villager", "overlays": ["type/plains", "profession/cleric"], "h": 1.95},
    "z1": {"mob": "zombie", "h": 1.95},
    "z2": {"mob": "zombie", "h": 1.95},
}


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="town-dusk")
    D, N = "town-dusk", "town-night"

    # 01 HOOK: lantern line at dusk, kid's lantern dark at the end of the row.
    sb.add_shot("01", set_name=D, subject="kid", shot="wide", azimuth=-24, azimuth_to=-14, fov=66, fov_to=62, headroom=0.36,
        card="Hook=lit lantern row, kid's dark at the end | Size=wide | Continuity=golem west lighting eastward",
        figs={
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": -80, "look": "cam"},
            "vkid1": {"at": [-4.5, 0.0, 4.3], "facing": -85, "look": "golem"},
            "vkid2": {"at": [-6.0, 0.0, 4.3], "facing": -85, "look": "golem"},
            "golem": {"walk": {"via": [[-5.4, 0.0, 4.2], [-5.2, 0.0, 4.3]], "frames": [0, 44]}, "facing": -90, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": 30, "len": 28}, {"kind": "expr", "f": 4, "expr": "sad"}],
            "golem": [{"kind": "reach", "f": "@lit", "target": [-4.5, 1.0, 4.3], "len": 26}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"},
               {"id": "lantg", "item": "lantern", "heldBy": "golem"}],
        raw={"glints": [{"actor": "vkid1", "f": 8, "kind": "joy"}, {"actor": "vkid2", "f": 4, "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 02 The crack, close.
    sb.add_shot("02", set_name=D, subject="kid", shot="prop_closeup",
        card="Purpose=the cracked lantern, shown not explained | Size=prop close-up | Continuity=kid solo, lantern in hands",
        figs={"kid": {"at": [-3.0, 0.0, 4.5], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@cracked", "expr": "worried"}, {"kind": "headShake", "f": "@cracked", "len": 22}, {"kind": "badge", "f": "@cracked", "len": 26, "badge": "?"}]},
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 03 Golem lights each kid down the lane.
    sb.add_shot("03", set_name=D, subject="golem", shot="wide", azimuth=-16, azimuth_to=-8,
        card="Purpose=golem lighting lanterns one by one | Size=wide tracking | Continuity=golem east along the row",
        figs={
            "golem": {"walk": {"via": [[-7.5, 0.0, 4.2], [-3.4, 0.0, 4.4]], "frames": [0, 50]}, "facing": -90, "look": "kid"},
            "vkid2": {"at": ["-6.0", 0.0, 4.3][0] and [-6.0, 0.0, 4.3], "facing": -85, "look": "golem"},
            "vkid1": {"at": [-4.5, 0.0, 4.3], "facing": -85, "look": "golem"},
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": -80, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "reach", "f": "@lit", "target": [-4.5, 1.0, 4.3], "len": 26}],
            "vkid1": [{"kind": "bounce", "f": 30, "n": 2, "every": 12, "hop": 0.22}],
        },
        props=[{"id": "lantg", "item": "lantern", "heldBy": "golem"},
               {"id": "lantv2", "item": "lantern", "heldBy": "vkid2"},
               {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"held": {"vkid2": [{"f": 10, "item": "lantv2"}], "vkid1": [{"f": 30, "item": "lantv1"}]},
             "glints": [{"actor": "vkid2", "f": 10, "kind": "joy"}, {"actor": "vkid1", "f": 30, "kind": "joy"}]},
        compose={"see": [{"id": "golem", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": "golem", "start": 0, "end": 1, "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "track", "subject": "golem", "start": 1, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 04 Villager kids lit first, one by one (vkid close).
    sb.add_shot("04", set_name=D, subject="vkid1", shot="wide", fov=58, fov_to=54,
        card="Purpose=villager kids lit first | Size=medium | Continuity=vkid1 west of kid, golem behind",
        figs={
            "vkid1": {"at": [-4.5, 0.0, 4.3], "facing": 85, "look": "golem"},
            "golem": {"at": [-5.6, 0.0, 2.8], "facing": -75, "look": "vkid1"},
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": 70, "look": "vkid1"},
        },
        acts={
            "golem": [{"kind": "reach", "f": "@by", "target": [-4.5, 1.0, 4.3], "len": 26}],
            "vkid1": [{"kind": "bounce", "f": "@by", "n": 3, "every": 12, "hop": 0.25}, {"kind": "expr", "f": "@by", "expr": "happy"}],
            "kid": [{"kind": "headDrop", "f": "@first", "len": 26}],
        },
        props=[{"id": "lantg", "item": "lantern", "heldBy": "golem"}, {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"glints": [{"actor": "vkid1", "f": "@by", "kind": "joy"}]},
        compose={"see": [{"id": "vkid1", "f": [4, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-4.8, 0.7, 3.8], "facing": 0, "h": 2.7, "min_d": 9.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 05 Golem stops at the kid, sees the crack.
    sb.add_shot("05", set_name=D, subject={"at": [-3.6, 0.7, 4.4], "facing": 0, "h": 2.7, "min_d": 8.5}, shot="two_shot",
        card="Purpose=golem stops, sees the crack | Size=two-shot | Continuity=golem west towering, kid east small",
        figs={
            "golem": {"at": [-4.2, 0.0, 4.3], "facing": -70, "look": "kid"},
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": 65, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "headDrop", "f": "@crack", "len": 28}, {"kind": "reach", "f": "@stopped", "target": [-3.0, 0.9, 4.9], "len": 26}],
            "kid": [{"kind": "expr", "f": "@me", "expr": "worried"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}, {"id": "lantg", "item": "lantern", "heldBy": "golem"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "golem", "f": [4, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-3.6, 0.7, 4.4], "facing": 0, "h": 2.7, "min_d": 8.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 06 Golem shakes his head and walks away.
    sb.add_shot("06", set_name=D, subject="golem", shot="medium", azimuth=18, azimuth_to=12,
        card="Purpose=headshake, golem walks away west | Size=medium | Continuity=golem exit west, kid watches",
        figs={
            "golem": {"walk": {"via": [[-4.2, 0.0, 4.3], [-9.0, 0.0, 4.2]], "frames": [0, 42]}, "facing": 90, "look": "cam"},
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": 80, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "headShake", "f": "@shook", "len": 30}],
            "kid": [{"kind": "headDrop", "f": "@away", "len": 28}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "golem", "f": [4, "end"]}], "open": False})

    # 07 Kid holds his lantern to their flames, hoping it catches.
    sb.add_shot("07", set_name=D, subject="two:kid,vkid1", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=holding lantern to their flames | Size=two-shot 1.5m apart | Continuity=vkid1 west with lit lantern",
        figs={
            "kid": {"at": [-3.0, 0.0, 4.5], "facing": 75, "look": "vkid1"},
            "vkid1": {"at": [-4.5, 0.0, 4.3], "facing": -75, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@flames", "target": [-4.3, 1.0, 4.4], "len": 34}],
            "vkid1": [{"kind": "expr", "f": 6, "expr": "happy"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}, {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"glints": [{"actor": "kid", "f": "@catch", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "vkid1", "f": [4, "end"]}], "open": False})

    # 08 It lit for a second; the wind killed it.
    sb.add_shot("08", set_name=D, subject="kid", shot="face_closeup",
        card="Purpose=brief light, then wind kills it | Size=face close-up | Continuity=solo kid, lantern raised",
        figs={"kid": {"at": [-3.0, 0.0, 4.5], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@second", "target": [-3.0, 1.2, 5.0], "len": 26}, {"kind": "expr", "f": "@lit", "expr": "excited"}, {"kind": "expr", "f": "@killed", "expr": "sad"}, {"kind": "headDrop", "f": "@killed", "len": 26}]},
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        raw={"glints": [{"actor": "kid", "f": "@lit", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 09 Kid begs the baker for clay at the stall.
    sb.add_shot("09", set_name=D, subject="two:kid,baker", shot="two_shot", elevation=14, elevation_to=12,
        card="Purpose=begging the baker for clay | Size=two-shot depth | Continuity=baker behind stall north, kid south facing him",
        figs={
            "baker": {"at": [-8.6, 0.0, 1.6], "facing": 0, "look": "kid"},
            "kid": {"at": [-11.5, 0.0, 3.2], "facing": -135, "look": "baker"},
        },
        acts={
            "kid": [{"kind": "present", "f": "@clay", "len": 30}, {"kind": "expr", "f": "@begged", "expr": "worried"}],
            "baker": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "baker", "f": [4, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": {"at": [-10.2, 0.7, 2.4], "facing": 0, "h": 2.0, "min_d": 9.0}, "start": 0, "end": 1, "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "hold", "subject": {"at": [-10.2, 0.7, 2.4], "facing": 0, "h": 2.0, "min_d": 9.0}, "start": 1, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 10 Baker shakes his head: no clay holds that crack.
    sb.add_shot("10", set_name=D, subject="baker", shot="medium", azimuth=-14, azimuth_to=-8, elevation=14, elevation_to=12,
        card="Purpose=baker refuses kindly | Size=medium | Continuity=baker behind counter, kid foreground back",
        figs={
            "baker": {"at": [-8.6, 0.0, 1.6], "facing": 0, "look": "kid"},
            "kid": {"at": [-11.5, 0.0, 3.2], "facing": -135, "look": "baker"},
        },
        acts={
            "baker": [{"kind": "headShake", "f": "@shook", "len": 30}],
            "kid": [{"kind": "headDrop", "f": "@crack", "len": 28}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "baker", "f": [4, "end"]}], "open": False})

    # 11 Kid asks the cleric for a new wick.
    sb.add_shot("11", set_name=D, cut=True, subject="two:kid,cleric", shot="two_shot", azimuth=-30, azimuth_to=-20,
        card="Purpose=asking the cleric for a wick | Size=two-shot | Continuity=cleric cottage front east lane",
        figs={
            "kid": {"walk": {"via": [[10.3, 0.0, 4.3], [11.0, 0.0, 4.2]], "frames": [0, 36]}, "facing": -90, "look": "cleric"},
            "cleric": {"at": [12.5, 0.0, 3.0], "facing": 115, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "present", "f": "@wick", "len": 28}],
            "cleric": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "cleric", "f": [6, "end"]}], "open": False})

    # 12 Cleric points at the crack, shakes his head too.
    sb.add_shot("12", set_name=D, subject="cleric", shot="medium", azimuth=16, azimuth_to=10,
        card="Purpose=cleric refuses too | Size=medium | Continuity=cleric foreground, kid small beside",
        figs={
            "cleric": {"at": [12.5, 0.0, 3.0], "facing": 115, "look": "kid"},
            "kid": {"at": [11.0, 0.0, 4.2], "facing": -70, "look": "cleric"},
        },
        acts={
            "cleric": [{"kind": "point", "f": "@crack", "target": [11.0, 0.9, 4.6], "len": 26}, {"kind": "headShake", "f": "@shook", "len": 26}],
            "kid": [{"kind": "headDrop", "f": "@too", "len": 26}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        compose={"see": [{"id": "cleric", "f": [4, "end"]}], "open": False})

    # 13 Kid walks home dark behind the glowing kids.
    sb.add_shot("13", set_name=D, subject="kid", shot="follow_rear", azimuth=168, azimuth_to=176,
        card="Purpose=dark walk home behind glowing kids | Size=wide follow-rear | Continuity=lit kids ahead east, kid dark behind",
        figs={
            "kid": {"walk": {"via": [[2.0, 0.0, 4.5], [10.0, 0.0, 4.4]], "frames": [0, 58]}, "facing": -90},
            "vkid1": {"walk": {"via": [[5.0, 0.0, 4.3], [13.0, 0.0, 4.3]], "frames": [0, 58]}, "facing": -90},
            "vkid2": {"walk": {"via": [[6.5, 0.0, 4.3], [14.0, 0.0, 4.3]], "frames": [0, 58]}, "facing": -90},
        },
        acts={"kid": [{"kind": "headDrop", "f": "@dark", "len": 34}]},
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"},
               {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"},
               {"id": "lantv2", "item": "lantern", "heldBy": "vkid2"}],
        raw={"glints": [{"actor": "vkid1", "f": 6, "kind": "joy"}, {"actor": "vkid2", "f": 10, "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "follow_rear", "move": "cut", "subject": "kid", "start": 0, "end": 1, "azimuth": 168, "azimuthTo": 176}, {"shot": "follow_rear", "move": "track", "subject": "kid", "start": 1, "end": "end", "azimuth": 168, "azimuthTo": 176}]})

    # 14 Then the golem came back for him.
    sb.add_shot("14", set_name=D, subject="golem", shot="wide", azimuth=-16, azimuth_to=-10,
        card="Purpose=golem returns down the lane | Size=wide | Continuity=golem west walking east to the kid",
        figs={
            "golem": {"walk": {"via": [[2.0, 0.0, 4.2], [5.2, 0.0, 4.3]], "frames": [0, 46]}, "facing": -90, "look": "kid"},
            "kid": {"walk": {"via": [[10.0, 0.0, 4.4], [11.0, 0.0, 4.3]], "frames": [0, 46]}, "facing": -90, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "reach", "f": "@back", "target": [11.0, 1.0, 4.3], "len": 24}],
            "kid": [{"kind": "expr", "f": "@back", "expr": "shock"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}, {"id": "lantg", "item": "lantern", "heldBy": "golem"},
               {"id": "clay", "item": "clay_ball", "heldBy": "golem"}],
        compose={"see": [{"id": "golem", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": "golem", "start": 0, "end": 1, "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "track", "subject": "golem", "start": 1, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 15 Golem presses clay into the crack.
    sb.add_shot("15", set_name=D, subject="two:golem,kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=clay pressed into the crack | Size=medium two-shot | Continuity=golem leaning to kid's lantern",
        figs={
            "golem": {"at": [9.8, 0.0, 4.3], "facing": -80, "look": "kid"},
            "kid": {"at": [11.0, 0.0, 4.3], "facing": 75, "look": "golem"},
        },
        acts={
            "golem": [{"kind": "place", "f": "@pressed", "target": [11.0, 0.9, 4.7], "len": 30}],
            "kid": [{"kind": "expr", "f": "@took", "expr": "worried"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}, {"id": "clay", "item": "clay_ball", "heldBy": "golem"}],
        raw={"glints": [{"actor": "kid", "f": 48, "kind": "joy"}]},
        compose={"see": [{"id": "golem", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 16 It lit: glowing, walking home with everyone.
    sb.add_shot("16", set_name=D, subject="kid", shot="wide", azimuth=-14, azimuth_to=-8,
        card="Purpose=lit at last, walking home glowing | Size=wide tracking | Continuity=kid centre, lit kids around",
        figs={
            "kid": {"walk": {"via": [[11.0, 0.0, 4.3], [16.0, 0.0, 4.3]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
            "vkid1": {"walk": {"via": [[13.5, 0.0, 3.4], [14.6, 0.0, 3.4]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
            "vkid2": {"walk": {"via": [[12.5, 0.0, 3.4], [13.4, 0.0, 3.4]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@lit", "expr": "happy_tears"}, {"kind": "bounce", "f": "@glowing", "n": 2, "every": 13, "hop": 0.22}],
            "vkid1": [{"kind": "bounce", "f": "@glowing", "n": 2, "every": 13, "hop": 0.22}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"},
               {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"},
               {"id": "lantv2", "item": "lantern", "heldBy": "vkid2"}],
        raw={"glints": [{"actor": "kid", "f": "@glowing", "kind": "joy"}, {"actor": "vkid1", "f": "@glowing", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 17 Night: bell, zombies pour through the gate. (CUT to town-night)
    sb.add_shot("17", set_name=N, subject="golem", shot="wide", azimuth=-18, azimuth_to=-12,
        card="Purpose=bell tolls, zombies pour through gate | Size=wide | Continuity=golem enters gate from west",
        figs={
            "golem": {"walk": {"via": [[2.0, 0.0, 4.6], [8.0, 0.0, 4.6]], "frames": [0, 46]}, "facing": -90, "look": "z1"},
            "z1": {"walk": {"via": [[14.0, 0.0, 3.4], [9.5, 0.0, 3.5]], "frames": [12, 52]}, "facing": 90, "look": "golem"},
            "z2": {"walk": {"via": [[15.0, 0.0, 4.4], [12.5, 0.0, 4.3]], "frames": [18, 56]}, "facing": 90, "look": "golem"},
        },
        acts={"golem": [{"kind": "expr", "f": "@bell", "expr": "angry"}]},
        compose={"see": [{"id": "golem", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": "golem", "start": 0, "end": 1, "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "track", "subject": "golem", "start": 1, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 18 Golem charges in, swinging both arms.
    sb.add_shot("18", set_name=N, subject="golem-low", shot="medium", azimuth=-16, azimuth_to=-10,
        card="Purpose=golem fighting at the gate | Size=medium | Continuity=golem-low at gate gap, zombies airborne east",
        figs={
            "golem-low": {"at": [8.0, 0.0, 4.6], "facing": -90, "look": "z1"},
            "z1": {"keys": [
                {"f": 0, "at": [10.0, 0.0, 3.5], "facing": 90},
                {"f": "@swinging", "at": [9.4, 0.0, 3.5], "facing": 90},
                {"f": "@swinging + 16", "at": [12.5, 2.6, 3.2], "facing": 90, "tilt": [-38, 18]},
                {"f": "end", "at": [15.0, 0.0, 1.6], "facing": 90, "tilt": [-72, 24]},
            ]},
            "z2": {"keys": [
                {"f": 0, "at": [11.0, 0.0, 4.3], "facing": 90},
                {"f": 52, "at": [9.6, 0.0, 4.2], "facing": 90},
                {"f": 74, "at": [12.8, 2.7, 4.6], "facing": 90, "tilt": [-32, -20]},
                {"f": "end", "at": [15.5, 0.0, 4.8], "facing": 90, "tilt": [-70, -18]},
            ]},
        },
        acts={
            "golem-low": [{"kind": "golemSmash", "f": "@swinging", "target": [9.6, 1.1, 3.6], "n": 3, "every": 24, "amt": 1.1}],
            "z1": [{"kind": "hurt", "f": "@swinging"}],
        },
        raw={"bursts": [{"f": "@swinging", "at": [9.6, 1.2, 3.6], "colors": ["#ffffff", "#d8e0e8", "#74a852"], "n": 14, "speed": 3.2, "size": 0.12}],
             "tags": ["lead:golem-low", "airborne:z1@40-end", "airborne:z2@60-end", "ignore:z1", "ignore:z2"]},
        compose={"see": [{"id": "golem-low", "f": [6, "end"]}], "open": False})

    # 19 Kid finds two lost kids crying in the black woods.
    sb.add_shot("19", set_name=N, subject="two:kid,vkid1", shot="two_shot", azimuth=-14, azimuth_to=-8,
        card="Purpose=lost kids found in the dark woods | Size=two-shot | Continuity=kid arrives west, kids huddled east",
        figs={
            "kid": {"walk": {"via": [[13.5, 0.0, 4.3], [15.2, 0.0, 4.2]], "frames": [0, 44]}, "facing": -90, "look": "vkid1"},
            "vkid1": {"at": [16.8, 0.0, 4.0], "facing": 100, "look": "kid"},
            "vkid2": {"at": [17.6, 0.0, 4.4], "facing": 85, "look": "kid"},
        },
        acts={
            "vkid1": [{"kind": "headGrab", "f": "@crying", "len": 30}, {"kind": "expr", "f": 6, "expr": "worried"}],
            "vkid2": [{"kind": "headGrab", "f": "@crying", "len": 30}],
            "kid": [{"kind": "expr", "f": "@found", "expr": "shock"}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}],
        raw={"glints": [{"actor": "kid", "f": "@found", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "vkid1", "f": [10, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": {"at": [16.5, 0.7, 4.1], "facing": 0, "h": 2.0, "min_d": 9.5}, "start": 0, "end": 1, "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "hold", "subject": {"at": [16.5, 0.7, 4.1], "facing": 0, "h": 2.0, "min_d": 9.5}, "start": 1, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 20 He gives them his lit lantern and takes their hands.
    sb.add_shot("20", set_name=N, subject="kid", shot="medium", azimuth=-16, azimuth_to=-10,
        card="Purpose=gives away his lit lantern | Size=medium | Continuity=kid west giving east to vkid1",
        figs={
            "kid": {"at": [15.2, 0.0, 4.2], "facing": -75, "look": "vkid1"},
            "vkid1": {"at": [16.8, 0.0, 4.0], "facing": 95, "look": "kid"},
            "vkid2": {"at": [17.6, 0.0, 4.4], "facing": 85, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@gave", "target": [16.8, 0.9, 4.0], "len": 34}, {"kind": "expr", "f": "@gave", "expr": "happy"}],
            "vkid1": [{"kind": "reach", "f": "@gave", "target": [15.4, 0.9, 4.1], "len": 26}],
        },
        props=[{"id": "lantkid", "item": "lantern", "heldBy": "kid"}, {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"held": {"kid": [{"f": 0, "item": "lantkid"}, {"f": "@gave", "item": None}],
                      "vkid1": [{"f": 0, "item": None}, {"f": "@gave", "item": "lantv1"}]},
             "glints": [{"actor": "vkid1", "f": "@gave", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 21 Through the dark while zombies circle them.
    sb.add_shot("21", set_name=N, subject="kid", shot="follow_rear", azimuth=164, azimuth_to=174,
        card="Purpose=guiding lost kids through the dark, zombies circling | Size=wide follow-rear | Continuity=single lantern glow moving east",
        figs={
            "kid": {"walk": {"via": [[15.2, 0.0, 4.2], [21.0, 0.0, 4.0]], "frames": [0, 56]}, "facing": -90, "look": "vkid1"},
            "vkid1": {"walk": {"via": [[16.8, 0.0, 4.0], [22.0, 0.0, 3.9]], "frames": [4, 58]}, "facing": -90, "look": "kid"},
            "vkid2": {"walk": {"via": [[17.5, 0.0, 4.4], [21.5, 0.0, 4.5]], "frames": [8, 60]}, "facing": -90, "look": "kid"},
            "z1": {"walk": {"via": [[16.0, 0.0, 2.2], [22.0, 0.0, 2.0]], "frames": [6, 58]}, "facing": -90, "look": "kid"},
            "z2": {"walk": {"via": [[15.0, 0.0, 5.9], [21.0, 0.0, 6.1]], "frames": [10, 58]}, "facing": -90, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": 8, "target": [16.8, 0.8, 4.0], "len": 34}],
            "vkid1": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        props=[{"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"glints": [{"actor": "vkid1", "f": 10, "kind": "joy"}], "tags": ["ignore:z1", "ignore:z2"]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 22 Behind them, the golem holds the gate alone, cracking. (CUT to gate)
    sb.add_shot("22", set_name=N, cut=True, subject="golem-med", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=golem alone at the gate, cracking | Size=medium | Continuity=gate gap west, zombies east airborne",
        figs={
            "golem-med": {"at": [8.0, 0.0, 4.6], "facing": -90, "look": "z1"},
            "z1": {"keys": [
                {"f": 0, "at": [10.2, 0.0, 3.5], "facing": 90},
                {"f": "@alone", "at": [9.6, 0.0, 3.5], "facing": 90},
                {"f": "@alone + 16", "at": [12.8, 2.5, 3.2], "facing": 90, "tilt": [-36, 16]},
                {"f": "end", "at": [15.0, 0.0, 1.8], "facing": 90, "tilt": [-70, 22]},
            ]},
            "z2": {"at": [11.5, 0.0, 4.4], "facing": 90, "look": "golem-med"},
        },
        acts={
            "golem-med": [{"kind": "golemSmash", "f": "@alone", "target": [9.8, 1.1, 3.6], "n": 2, "every": 26, "amt": 1.0}],
            "z1": [{"kind": "hurt", "f": "@alone"}],
        },
        raw={"bursts": [{"f": "@alone", "at": [9.8, 1.2, 3.6], "colors": ["#ffffff", "#d8e0e8"], "n": 12, "speed": 3.0, "size": 0.12}],
             "tags": ["lead:golem-med", "airborne:z1@40-end", "ignore:z1", "ignore:z2"]},
        compose={"see": [{"id": "golem-med", "f": [6, "end"]}], "open": False})

    # 23 Kids hidden in the hollow tree; kid sits in the dark by the glow.
    sb.add_shot("23", set_name=N, subject="two:kid,vkid1", shot="wide", azimuth=-14, azimuth_to=-8,
        card="Purpose=kids sheltered, kid sits dark by their glow | Size=wide | Continuity=hut east back, pair foreground",
        figs={
            "kid": {"at": [20.0, 0.0, 4.4], "facing": -60, "look": "vkid1"},
            "vkid1": {"at": [20.6, 0.0, 4.1], "facing": 65, "look": "kid"},
            "vkid2": {"walk": {"via": [[21.5, 0.0, 4.5], [21.5, 0.0, 2.4]], "frames": [0, 36]}, "facing": 180, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "sit", "f": 24, "len": 60}, {"kind": "headDrop", "f": "@dark", "len": 30}],
            "vkid1": [{"kind": "sit", "f": 20, "len": 60}, {"kind": "expr", "f": 24, "expr": "happy"}],
            "vkid2": [{"kind": "point", "f": "@hid", "target": spots["hut_door"], "len": 22}],
        },
        props=[{"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": "two:kid,vkid1", "start": 0, "end": 1, "azimuth": -14, "azimuthTo": -8, "fov": 54, "fovTo": 50}, {"shot": "wide", "subject": "two:kid,vkid1", "start": 1, "end": "end", "azimuth": -14, "azimuthTo": -8, "fov": 54, "fovTo": 50}]})

    # 24 Heavy footsteps; he closes his eyes in the dark.
    sb.add_shot("24", set_name=N, subject="kid", shot="face_closeup",
        card="Purpose=footsteps in the dark, eyes close | Size=face close-up | Continuity=seated kid, golem silhouette approaching west",
        figs={
            "kid": {"at": [20.0, 0.0, 4.4], "facing": 20, "look": "cam"},
            "golem-high": {"walk": {"via": [[12.0, 0.0, 4.0], [17.2, 0.0, 4.1]], "frames": [10, 54]}, "facing": -90, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@footsteps", "expr": "shock"}, {"kind": "headDrop", "f": "@closed", "len": 34}],
        },
        props=[{"id": "lantg2", "item": "lantern", "heldBy": "golem-high"}],
        raw={"rim": {"from": [14, 4, 10], "color": "#ffd9a8", "i": 0.8}},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 25 Nothing happened?
    sb.add_shot("25", set_name=N, subject="kid", shot="reaction_closeup",
        card="Purpose=nothing happened, eyes still shut | Size=reaction close-up | Continuity=solo kid seated in dark",
        figs={"kid": {"at": [20.0, 0.0, 4.4], "facing": 10, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@happened", "expr": "shock"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 26 Golem lights a second lantern for him.
    sb.add_shot("26", set_name=N, subject="two:golem-high,kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=second lantern lit for the kid | Size=medium two-shot | Continuity=golem west leaning to seated kid",
        figs={
            "golem-high": {"at": [18.2, 0.0, 4.2], "facing": -70, "look": "kid"},
            "kid": {"at": [20.0, 0.0, 4.4], "facing": 65, "look": "golem-high"},
        },
        acts={
            "golem-high": [{"kind": "reach", "f": "@lit", "target": [20.0, 0.8, 4.6], "len": 34}],
            "kid": [{"kind": "expr", "f": "@knelt", "expr": "shock"}],
        },
        props=[{"id": "lantg2", "item": "lantern", "heldBy": "golem-high"}, {"id": "lantkid2", "item": "lantern", "heldBy": "kid"}],
        raw={"held": {"kid": [{"f": 0, "item": None}, {"f": "@lit", "item": "lantkid2"}],
                      "golem-high": [{"f": 0, "item": "lantg2"}, {"f": "@lit", "item": None}]},
             "glints": [{"actor": "kid", "f": "@lit", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "golem-high", "f": [4, "end"]}], "open": False})

    # 27 Eyes open: both lanterns glowing.
    sb.add_shot("27", set_name=N, subject="two:kid,vkid1", shot="medium", azimuth=-12, azimuth_to=-6,
        card="Purpose=both lanterns glowing, happy tears | Size=medium | Continuity=seated pair, golem behind",
        figs={
            "kid": {"at": [20.0, 0.0, 4.4], "facing": -30, "look": "vkid1"},
            "vkid1": {"at": [20.6, 0.0, 4.1], "facing": 65, "look": "kid"},
            "golem-high": {"at": [17.5, 0.0, 4.0], "facing": -80, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@opened", "expr": "happy_tears", "len": 60}],
            "vkid1": [{"kind": "bounce", "f": "@glowing", "n": 3, "every": 12, "hop": 0.24}],
        },
        props=[{"id": "lantkid2", "item": "lantern", "heldBy": "kid"}, {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"}],
        raw={"glints": [{"actor": "kid", "f": "@glowing", "kind": "joy"}, {"actor": "vkid1", "f": "@glowing", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 28 Next dusk: he lights every kid's lantern down the lane. (CUT to town-dusk)
    sb.add_shot("28", set_name=D, cut=True, subject="kid", shot="wide", azimuth=16, azimuth_to=10,
        card="Purpose=next dusk, lighting every kid's lantern westward | Size=wide tracking | Continuity=lanterns lit one by one",
        figs={
            "kid": {"walk": {"via": [[7.0, 0.0, 4.3], [-2.0, 0.0, 4.3]], "frames": [0, 54]}, "facing": 90, "look": "vkid1"},
            "vkid1": {"at": [4.5, 0.0, 4.2], "facing": -85, "look": "kid"},
            "vkid2": {"at": [6.5, 0.0, 4.3], "facing": -85, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": 8, "target": [4.5, 1.0, 4.2], "len": 28}, {"kind": "expr", "f": "@lit", "expr": "happy"}],
            "vkid1": [{"kind": "bounce", "f": 8, "n": 2, "every": 12, "hop": 0.24}],
            "vkid2": [{"kind": "bounce", "f": 44, "n": 2, "every": 12, "hop": 0.24}],
        },
        props=[{"id": "lantkid2", "item": "lantern", "heldBy": "kid"},
               {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"},
               {"id": "lantv2", "item": "lantern", "heldBy": "vkid2"}],
        raw={"held": {"vkid1": [{"f": 0, "item": None}, {"f": 8, "item": "lantv1"}],
                      "vkid2": [{"f": 0, "item": None}, {"f": 44, "item": "lantv2"}]},
             "glints": [{"actor": "vkid1", "f": 8, "kind": "joy"}, {"actor": "vkid2", "f": 44, "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 29 Baker smiles as the kid lights his lantern at the stall.
    sb.add_shot("29", set_name=D, subject="two:kid,baker", shot="medium", azimuth=-14, azimuth_to=-8, elevation=14, elevation_to=12,
        card="Purpose=baker smiles, his lantern lit by the kid | Size=medium | Continuity=stall west end of lane",
        figs={
            "kid": {"walk": {"via": [[-6.0, 0.0, 4.2], [-11.0, 0.0, 3.0]], "frames": [0, 40]}, "facing": -135, "look": "baker"},
            "baker": {"at": [-8.6, 0.0, 1.6], "facing": 0, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "reach", "f": "@smiled", "target": [-8.6, 0.9, 1.8], "len": 28}],
            "baker": [{"kind": "expr", "f": "@smiled", "expr": "happy"}, {"kind": "nod", "f": "@smiled", "len": 20}],
        },
        props=[{"id": "lantkid2", "item": "lantern", "heldBy": "kid"}, {"id": "lantb", "item": "lantern", "heldBy": "baker"}],
        raw={"held": {"baker": [{"f": 0, "item": None}, {"f": "@smiled", "item": "lantb"}]},
             "glints": [{"actor": "baker", "f": "@smiled", "kind": "joy"}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}, {"id": "baker", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "cut", "subject": {"at": [-10.2, 0.7, 2.4], "facing": 0, "h": 2.0, "min_d": 9.0}, "start": 0, "end": 1, "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}, {"shot": "wide", "move": "hold", "subject": {"at": [-10.2, 0.7, 2.4], "facing": 0, "h": 2.0, "min_d": 9.0}, "start": 1, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 30 Parade home at last, every lantern lit; loop line, fade on "home".
    sb.add_shot("30", set_name=D, subject={"at": [2.0, 0.7, 4.2], "facing": 0, "h": 2.2, "min_d": 10.0}, shot="wide",
        card="Purpose=parade of lit lanterns, loop line turns true | Size=held wide | Continuity=kid front centre, cleric at cottage east edge",
        figs={
            "kid": {"walk": {"via": [[-2.0, 0.0, 4.3], [4.5, 0.0, 4.2]], "frames": [0, 55]}, "facing": -90, "look": "cam"},
            "vkid1": {"walk": {"via": [[-1.0, 0.0, 4.3], [3.8, 0.0, 4.3]], "frames": [0, 55]}, "facing": -90, "look": "cam"},
            "vkid2": {"walk": {"via": [[0.0, 0.0, 4.3], [5.0, 0.0, 4.3]], "frames": [0, 55]}, "facing": -90, "look": "cam"},
            "golem": {"walk": {"via": [[-1.5, 0.0, 4.0], [3.5, 0.0, 4.0]], "frames": [0, 55]}, "facing": -90, "look": "kid"},
            "cleric": {"at": [5.5, 0.0, 3.0], "facing": 115, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "armsUp", "f": "@too", "len": 34}, {"kind": "expr", "f": "@lit", "expr": "happy_tears", "len": 70}],
            "vkid1": [{"kind": "bounce", "f": 12, "n": 4, "every": 13, "hop": 0.24}],
            "vkid2": [{"kind": "bounce", "f": 20, "n": 4, "every": 13, "hop": 0.24}],
            "cleric": [{"kind": "nod", "f": "@town", "len": 24}, {"kind": "expr", "f": "@town", "expr": "happy"}],
        },
        props=[{"id": "lantkid2", "item": "lantern", "heldBy": "kid"},
               {"id": "lantv1", "item": "lantern", "heldBy": "vkid1"},
               {"id": "lantv2", "item": "lantern", "heldBy": "vkid2"},
               {"id": "lantg", "item": "lantern", "heldBy": "golem"}],
        raw={"glints": [{"actor": "kid", "f": "@lantern", "kind": "joy"}, {"actor": "vkid1", "f": 8, "kind": "joy"}, {"actor": "vkid2", "f": 26, "kind": "joy"}],
             "fadeBlack": [[0, 0.0], ["@home + 24", 0.0], ["end", 1.0]]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [2.0, 0.7, 4.2], "facing": 0, "h": 2.2, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
