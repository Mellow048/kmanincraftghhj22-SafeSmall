#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-every-lie-grows-a-flower`.

Story: a girl lies to save her best friend after a tipped bread basket; every retelling
grows another flower in the square until the sunrise festival is blocked. She confesses
before everyone; the flowers wilt except the one her friend gives her.
Staging is authored for this film's own sets (square / bakery / nightpath) -- no
reference-film choreography is reused. One narration line = one shot, in script order.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROJ = Path(__file__).resolve().parents[1]
ROOT = PROJ.parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from safecraft import ShotBuilder  # noqa: E402


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", default_set="square")

    festival_sign = [{"at": spots["festival_at"], "facing": 0, "text": "FESTIVAL\nTODAY", "w": 2.0, "h": 0.9, "post": 1.7, "planks": "block/oak_planks", "lit": [[0, 0.95]]}]
    square_doors = [
        {"at": d, "hinge": "-x", "opens": "+z", "open": [[6 + i * 5, 0], [24 + i * 5, 1]]}
        for i, d in enumerate(spots["square_doors"])
    ]
    BASKET = spots["basket_at"]

    # 01 HOOK: square full of flowers, girl small among them.
    sb.add_shot("01", set_name="square", subject="girl", shot="wide",
        card="Hook=lie-flowers fill the square, girl alone among them | Size=wide | Continuity=flowers everywhere, girl centre",
        figs={
            "girl": {"at": [0.0, 0.0, 4.5], "facing": 8, "look": "cam"},
            "hero": {"at": [-2.2, 0.0, 4.0], "facing": -30, "look": "girl"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 130, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "headDrop", "f": "@lie", "len": 34}, {"kind": "expr", "f": 4, "expr": "worried"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": 60}],
            "eld1": [{"kind": "expr", "f": 0, "expr": "worried", "len": 60}],
        },
        raw={"glints": [{"actor": "girl", "f": "@lie", "kind": "joy"}]},
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 02 One lie to save my best friend.
    sb.add_shot("02", set_name="square", subject="two:girl,hero", shot="two_shot",
        card="Purpose=one lie to save my best friend | Size=two-shot 1.8m apart | Continuity=hero right, girl left",
        figs={
            "girl": {"at": [0.0, 0.0, 4.5], "facing": -35, "look": "hero"},
            "hero": {"at": [1.8, 0.0, 4.2], "facing": 35, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "headDrop", "f": "@friend", "len": 30}, {"kind": "expr", "f": 2, "expr": "worried"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": 55}, {"kind": "headShake", "f": 30, "len": 18}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}, {"id": "hero", "f": [4, "end"]}], "open": False})

    # 03 Basket of bread fell outside the bakery; rival bolts past.
    sb.add_shot("03", set_name="square", subject="hero", shot="three_quarter",
        card="Purpose=basket fell outside bakery | Size=medium tracking hero | Continuity=basket ground centre, rival crosses behind",
        figs={
            "hero": {"walk": {"via": [[1.8, 0.0, 4.2], [3.2, 0.0, 3.8]], "frames": [0, 34]}, "facing": -90, "look": "cam"},
            "rival": {"walk": {"via": [[10.0, 0.0, 3.1], [-8.0, 0.0, 3.6]], "frames": [10, 58]}, "facing": 90, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "reach", "f": "@bread", "target": BASKET, "len": 22}],
            "rival": [{"kind": "expr", "f": 12, "expr": "excited"}, {"kind": "wave", "f": 20, "side": "r", "len": 24}],
        },
        props=[{"id": "bread", "item": "bread", "heldBy": "hero"}],
        raw={"items": [
            {"item": "bread", "from": [3.5, 0.7, 3.5], "land": [3.0, 0.05, 3.9], "f": "@fell", "dur": 9},
            {"item": "bread", "from": [3.9, 0.7, 3.4], "land": [4.3, 0.05, 3.1], "f": "@fell", "dur": 11},
        ]},
        compose={"see": [{"id": "hero", "f": [4, "end"]}], "open": False})

    # 04 Friend frozen with bread all around him.
    sb.add_shot("04", set_name="square", subject="hero", shot="medium", azimuth=-20, azimuth_to=-12,
        card="Purpose=friend frozen amid fallen bread | Size=medium | Continuity=hero at basket, bread on ground",
        figs={
            "hero": {"at": [3.2, 0.0, 3.8], "facing": 85, "look": "cam"},
            "rival": {"walk": {"via": [[-8.0, 0.0, 3.6], [-11.0, 0.0, 3.9]], "frames": [0, 30]}, "facing": 90, "look": "cam"},
        },
        acts={
            "hero": [{"kind": "expr", "f": "@frozen", "expr": "shock"}, {"kind": "armsUp", "f": "@bread", "len": 24}],
        },
        props=[{"id": "bread", "item": "bread", "heldBy": "hero"}],
        raw={"items": [
            {"item": "bread", "from": [4.2, 0.6, 3.6], "land": [3.3, 0.05, 4.1], "f": 6, "dur": 9},
            {"item": "bread", "from": [4.2, 0.6, 3.6], "land": [4.6, 0.05, 3.2], "f": 10, "dur": 9},
        ]},
        compose={"see": [{"id": "hero", "f": [4, "end"]}], "open": False})

    # 05 Rival ran past laughing and disappeared down the lane.
    sb.add_shot("05", set_name="square", subject="two:girl,hero", shot="wide",
        card="Purpose=rival disappeared down the lane | Size=wide two-shot | Continuity=lane west emptying, pair watching",
        figs={
            "girl": {"at": [1.4, 0.0, 3.9], "facing": 80, "look": "rival"},
            "hero": {"at": [3.9, 0.0, 3.7], "facing": 75, "look": "rival"},
            "rival": {"walk": {"via": [[-11.0, 0.0, 3.9], [-15.0, 0.0, 4.0]], "frames": [0, 38]}, "facing": 90, "look": "cam"},
        },
        acts={
            "girl": [{"kind": "point", "f": "@disappeared", "target": [-6.0, 1.0, 3.6], "len": 24}],
            "rival": [{"kind": "wave", "f": 4, "side": "l", "len": 26}, {"kind": "expr", "f": 6, "expr": "excited"}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}, {"id": "hero", "f": [4, "end"]}], "open": False})

    # 06 Girl arrives and sees the mess.
    sb.add_shot("06", set_name="square", subject="girl", shot="three_quarter",
        card="Purpose=girl arrives, sees the mess | Size=medium tracking | Continuity=girl west to basket east",
        figs={
            "girl": {"walk": {"via": [[-6.0, 0.0, 4.5], [1.4, 0.0, 3.9]], "frames": [0, 42]}, "facing": -90, "look": "hero"},
            "hero": {"at": [3.9, 0.0, 3.7], "facing": 85, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": "@arrived", "expr": "shock"}, {"kind": "headDrop", "f": "@mess", "len": 24}],
            "hero": [{"kind": "expr", "f": 0, "expr": "worried", "len": 60}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 07 Elder looks at the friend and asks who did it.
    sb.add_shot("07", set_name="square", cut=True, subject="two:eld1,hero", shot="two_shot",
        card="Purpose=elder asks who did it | Size=two-shot | Continuity=elder east facing hero, girl beside",
        figs={
            "eld1": {"at": [5.4, 0.0, 4.4], "facing": 95, "look": "hero"},
            "hero": {"at": [3.9, 0.0, 3.7], "facing": -75, "look": "eld1"},
            "girl": {"at": [2.0, 0.0, 3.2], "facing": -55, "look": "eld1"},
        },
        acts={
            "eld1": [{"kind": "point", "f": "@asked", "target": [3.9, 1.0, 3.7], "len": 24}],
            "hero": [{"kind": "headShake", "f": "@friend", "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}],
            "girl": [{"kind": "expr", "f": "@looked", "expr": "shock"}, {"kind": "headGrab", "f": "@looked", "len": 26}],
        },
        compose={"see": [{"id": "eld1", "f": [4, "end"]}, {"id": "hero", "f": [4, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "two_shot", "subject": {"at": [4.4, 0.7, 3.6], "facing": 0, "h": 2.0, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 12, "fov": 52, "fovTo": 48, "headroom": 0.3}]})

    # 08 Friend looks at her; she panics and lies. Solo close-up.
    sb.add_shot("08", set_name="square", subject="girl", shot="face_closeup",
        card="Purpose=panic and the lie | Size=face close-up | Continuity=solo girl look cam",
        figs={"girl": {"at": [2.2, 0.0, 4.1], "facing": 10, "look": "cam"}},
        acts={"girl": [{"kind": "expr", "f": "@panicked", "expr": "shock"}, {"kind": "badge", "f": "@lied", "len": 30, "badge": "?"}]},
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 09 "It was the rival." A flower pops up by her shoes.
    sb.add_shot("09", set_name="square", subject="girl", shot="three_quarter", azimuth=18, azimuth_to=26,
        card="Purpose=lie spoken, flower pops at her shoes | Size=medium | Continuity=girl points west to lane, rival protesting east",
        figs={
            "girl": {"at": [2.2, 0.0, 4.1], "facing": -102, "look": "rival"},
            "rival": {"at": [6.5, 0.0, 3.8], "facing": 100, "look": "girl"},
            "eld1": {"at": [5.4, 0.0, 4.4], "facing": 95, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "point", "f": "@rival", "target": [6.5, 1.0, 3.8], "len": 26}],
            "rival": [{"kind": "headShake", "f": "@rival", "len": 26}, {"kind": "armsUp", "f": "@rival", "len": 22}],
        },
        raw={
            "items": [{"item": "poppy", "from": [2.2, 1.7, 4.9], "land": [2.2, 0.05, 4.9], "f": "@popped", "dur": 9}],
            "glints": [{"actor": "girl", "f": "@popped", "kind": "joy"}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 10 They believed her; rival sent away in shame.
    sb.add_shot("10", set_name="square", cut=True, subject="rival", shot="wide",
        card="Purpose=elder believes the lie, rival sent away | Size=medium tracking exit | Continuity=rival west exit, girl head down",
        figs={
            "rival": {"walk": {"via": [[6.5, 0.0, 3.8], [-7.0, 0.0, 3.7]], "frames": [6, 52]}, "facing": 90, "look": "cam"},
            "eld1": {"at": [5.4, 0.0, 4.4], "facing": 95, "look": "rival"},
            "girl": {"at": [2.2, 0.0, 4.1], "facing": -40, "look": "rival"},
        },
        acts={
            "rival": [{"kind": "headShake", "f": "@shame", "len": 30}, {"kind": "armsUp", "f": 14, "len": 24}],
            "girl": [{"kind": "headDrop", "f": "@believed", "len": 32}],
            "eld1": [{"kind": "point", "f": "@away", "target": [-4.0, 1.0, 3.6], "len": 24}],
        },
        compose={"see": [{"id": "rival", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "rival", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 54, "fovTo": 50, "headroom": 0.3}]})

    # 11 Night walk home alone.
    sb.add_shot("11", set_name="nightpath", subject="girl", shot="follow_rear", azimuth=168, azimuth_to=176,
        card="Purpose=night walk home alone | Size=wide follow-rear | Continuity=girl east along lantern path",
        figs={"girl": {"walk": {"via": [[-10.0, 0.0, 4.5], [9.0, 0.0, 4.5]], "frames": [0, 56]}, "facing": -90}},
        acts={"girl": [{"kind": "headDrop", "f": 10, "len": 34}, {"kind": "expr", "f": 4, "expr": "sad"}]},
        compose={"see": [{"id": "girl", "f": [6, "end"]}], "open": False})

    # 12 More flowers along the dark path.
    sb.add_shot("12", set_name="nightpath", subject="girl", shot="high_angle", azimuth=-14, azimuth_to=-8,
        card="Purpose=flowers grown along her path | Size=high wide | Continuity=flower row beside her path",
        figs={"girl": {"walk": {"via": [[8.0, 0.0, 4.5], [13.0, 0.0, 4.3]], "frames": [0, 44]}, "facing": -90}},
        acts={"girl": [{"kind": "expr", "f": 4, "expr": "worried"}, {"kind": "headDrop", "f": "@dark", "len": 28}]},
        compose={"see": [{"id": "girl", "f": [6, "end"]}], "open": False})

    # 13 Morning: whole square full of flowers.
    sb.add_shot("13", set_name="square", cut=True, subject="girl", shot="wide",
        card="Purpose=morning square full of flowers | Size=wide establishing | Continuity=girl enters flower square",
        figs={
            "girl": {"walk": {"via": [[-8.0, 0.0, 4.5], [-1.0, 0.0, 4.4]], "frames": [0, 42]}, "facing": -90, "look": "cam"},
            "hero": {"at": [4.5, 0.0, 4.2], "facing": 120, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": "@full", "expr": "shock"}],
            "hero": [{"kind": "expr", "f": 0, "expr": "sad", "len": 60}],
        },
        compose={"see": [{"id": "girl", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "girl", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 54, "fovTo": 50, "headroom": 0.3}]})

    # 14 Festival today; nobody can cross the flowers.
    sb.add_shot("14", set_name="square", subject="girl", shot="three_quarter",
        card="Purpose=festival today behind the flower wall | Size=medium | Continuity=sign right of girl, elder at clock tower",
        figs={
            "girl": {"at": [-1.0, 0.0, 4.4], "facing": -55, "look": "eld1"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 130, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "point", "f": "@festival", "target": spots["festival_at"], "len": 24}],
            "eld1": [{"kind": "headShake", "f": "@cross", "len": 26}],
        },
        raw={"signs": festival_sign},
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 15 She pulls at the flowers; more grow back.
    sb.add_shot("15", set_name="square", subject="girl", shot="medium", azimuth=165, azimuth_to=175,
        card="Purpose=pulling flowers, they grow back | Size=medium | Continuity=kneeling at flower bed",
        figs={"girl": {"walk": {"via": [[-1.0, 0.0, 4.4], [-1.4, 0.0, 2.9]], "frames": [0, 26]}, "facing": 171}},
        acts={
            "girl": [{"kind": "kneel", "f": 26, "len": 44}, {"kind": "reach", "f": "@pulled", "target": [-1.4, 0.4, 2.0], "len": 30}],
        },
        raw={"items": [{"item": "poppy", "from": [-1.4, 0.5, 2.0], "land": [-1.4, 0.05, 2.0], "f": "@back", "dur": 8}]},
        compose={"see": [{"id": "girl", "f": [6, "end"]}], "open": False})

    # 16 Behind the bakery, her friend finds her hiding.
    sb.add_shot("16", set_name="square", subject="two:girl,hero", shot="two_shot",
        card="Purpose=friend finds her hiding behind bakery | Size=two-shot | Continuity=porch side",
        figs={
            "girl": {"at": [-2.0, 0.0, 2.8], "facing": -35, "look": "hero"},
            "hero": {"walk": {"via": [[5.0, 0.0, 3.6], [0.2, 0.0, 3.2]], "frames": [0, 40]}, "facing": 75, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": "@hiding", "expr": "shock"}, {"kind": "headDrop", "f": 18, "len": 26}],
            "hero": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        compose={"see": [{"id": "girl", "f": [6, "end"]}, {"id": "hero", "f": [10, "end"]}], "open": False})

    # 17 He holds out his hand quietly.
    sb.add_shot("17", set_name="square", subject="two:girl,hero", shot="medium",
        card="Purpose=quiet hand offered, no shouting | Size=medium two-shot | Continuity=hero reach to girl",
        figs={
            "girl": {"at": [-2.0, 0.0, 2.8], "facing": -35, "look": "hero"},
            "hero": {"at": [0.2, 0.0, 3.2], "facing": 60, "look": "girl"},
        },
        acts={
            "hero": [{"kind": "reach", "f": "@hand", "target": [-2.0, 0.8, 2.8], "len": 34}],
            "girl": [{"kind": "expr", "f": "@quietly", "expr": "sad"}, {"kind": "nod", "f": 36, "len": 18}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}, {"id": "hero", "f": [4, "end"]}], "open": False})

    # 18 They walk to the elder; she tells the truth at last.
    sb.add_shot("18", set_name="square", subject="two:girl,hero", shot="wide",
        card="Purpose=walk to elder, truth told | Size=wide tracking | Continuity=pair east toward clock tower",
        figs={
            "girl": {"walk": {"via": [[-2.0, 0.0, 2.8], [0.6, 0.0, 3.8]], "frames": [0, 52]}, "facing": -90, "look": "eld1"},
            "hero": {"walk": {"via": [[0.2, 0.0, 3.2], [1.0, 0.0, 4.2]], "frames": [0, 52]}, "facing": -90, "look": "eld1"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 130, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "headDrop", "f": "@truth", "len": 30}, {"kind": "expr", "f": "@truth", "expr": "sad"}],
            "eld1": [{"kind": "expr", "f": 30, "expr": "worried"}],
        },
        compose={"see": [{"id": "girl", "f": [6, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [1.2, 0.7, 3.8], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -10, "azimuthTo": -4, "fov": 60, "fovTo": 60, "headroom": 0.36}]})

    # 19 It was an accident, caught helping.
    sb.add_shot("19", set_name="square", subject="hero", shot="medium", azimuth=-16, azimuth_to=-10,
        card="Purpose=friend explains: accident while helping | Size=medium | Continuity=hero presents toward elder",
        figs={
            "hero": {"at": [1.0, 0.0, 4.2], "facing": -60, "look": "eld1"},
            "girl": {"at": [1.2, 0.0, 3.8], "facing": -55, "look": "hero"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 125, "look": "hero"},
        },
        acts={
            "hero": [{"kind": "present", "f": "@help", "len": 30}, {"kind": "headShake", "f": 20, "len": 20}],
            "girl": [{"kind": "nod", "f": "@accident", "len": 20}],
        },
        compose={"see": [{"id": "hero", "f": [4, "end"]}], "open": False})

    # 20 Rival comes back; elder believes them both.
    sb.add_shot("20", set_name="square", subject={"at": [0.8, 0.7, 3.6], "facing": 0, "h": 2.2, "min_d": 11.0}, shot="two_shot",
        card="Purpose=rival returns, elder believes them | Size=two-shot | Continuity=elder centre, rival right",
        figs={
            "rival": {"walk": {"via": [[-3.2, 0.0, 3.8], [-1.6, 0.0, 3.9]], "frames": [0, 36]}, "facing": -70, "look": "eld1"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 120, "look": "rival"},
            "girl": {"at": [1.6, 0.0, 2.9], "facing": -50, "look": "rival"},
        },
        acts={
            "eld1": [{"kind": "nod", "f": "@believed", "len": 26}, {"kind": "badge", "f": "@believed", "len": 30, "badge": "!"}],
            "rival": [{"kind": "expr", "f": "@back", "expr": "sad"}, {"kind": "headDrop", "f": "@back", "len": 26}],
            "girl": [{"kind": "expr", "f": "@both", "expr": "relief"}],
        },
        compose={"see": [{"id": "eld1", "f": [4, "end"]}, {"id": "rival", "f": [10, "end"]}], "open": False},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [0.8, 0.7, 3.6], "facing": 0, "h": 2.2, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]})

    # 21 Flowers wilted, except one in her hand.
    sb.add_shot("21", set_name="square-wilted", subject="girl", shot="medium",
        card="Purpose=flowers wilted, one poppy left | Size=medium close | Continuity=wilted square, poppy held",
        figs={
            "girl": {"at": [0.5, 0.0, 4.3], "facing": 5, "look": "cam"},
            "hero": {"at": [2.2, 0.0, 4.0], "facing": -45, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "expr", "f": "@except", "expr": "happy"}, {"kind": "reach", "f": "@hand", "target": [0.5, 0.8, 4.3], "len": 24}],
        },
        props=[{"id": "lastpoppy", "item": "poppy", "heldBy": "girl"}],
        raw={"glints": [{"actor": "girl", "f": "@except", "kind": "joy"}]},
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 22 Festival: doors open, friend gives her the last flower.
    sb.add_shot("22", set_name="square-wilted", subject="two:girl,hero", shot="wide",
        card="Purpose=festival doors open, last flower given | Size=wide | Continuity=doors swing, pair centre",
        figs={
            "girl": {"at": [0.5, 0.0, 4.3], "facing": -30, "look": "hero"},
            "hero": {"at": [2.2, 0.0, 4.0], "facing": 40, "look": "girl"},
            "rival": {"at": [-1.8, 0.0, 4.1], "facing": -50, "look": "girl"},
        },
        acts={
            "hero": [{"kind": "reach", "f": "@gave", "target": [0.5, 0.9, 4.3], "len": 30}, {"kind": "expr", "f": "@flower", "expr": "happy"}],
            "girl": [{"kind": "expr", "f": "@flower", "expr": "happy_tears", "len": 60}],
            "rival": [{"kind": "bounce", "f": 10, "n": 4, "every": 13, "hop": 0.3}, {"kind": "wave", "f": 16, "side": "r", "len": 34}],
        },
        props=[{"id": "lastpoppy", "item": "poppy", "heldBy": "hero"}],
        raw={"doors": square_doors, "signs": festival_sign},
        compose={"see": [{"id": "girl", "f": [4, "end"]}, {"id": "hero", "f": [4, "end"]}], "open": False})

    # 23 She told the truth before everyone in town.
    sb.add_shot("23", set_name="square-wilted", subject="girl", shot="medium",
        card="Purpose=truth told before everyone | Size=medium | Continuity=girl steps forward centre",
        figs={
            "girl": {"walk": {"via": [[0.5, 0.0, 4.3], [0.5, 0.0, 5.2]], "frames": [0, 26]}, "facing": 0, "look": "cam"},
            "hero": {"at": [2.2, 0.0, 4.0], "facing": 40, "look": "girl"},
            "eld1": {"at": [3.2, 0.0, 3.4], "facing": 125, "look": "girl"},
        },
        acts={
            "girl": [{"kind": "present", "f": "@truth", "len": 34}, {"kind": "expr", "f": "@finally", "expr": "happy"}],
            "eld1": [{"kind": "nod", "f": "@everyone", "len": 20}],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    # 24 Loop line over the last flower; fade to black.
    sb.add_shot("24", set_name="square-wilted", subject="girl", shot="face_closeup", fov=38, fov_to=34,
        card="Purpose=loop line over the last flower | Size=face close-up | Continuity=solo girl with poppy",
        figs={"girl": {"at": [0.5, 0.0, 5.2], "facing": 0, "look": "cam"}},
        acts={
            "girl": [{"kind": "expr", "f": 0, "expr": "happy_tears", "len": 80}, {"kind": "nod", "f": "@town", "len": 20}],
        },
        props=[{"id": "lastpoppy", "item": "poppy", "heldBy": "girl"}],
        raw={
            "glints": [{"actor": "girl", "f": "@square", "kind": "joy"}],
            "fadeBlack": [[0, 0.0], ["@square + 24", 0.0], ["end", 1.0]],
        },
        compose={"see": [{"id": "girl", "f": [4, "end"]}], "open": False})

    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
