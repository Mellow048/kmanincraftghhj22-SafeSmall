#!/usr/bin/env python3
"""Original shot choreography for `in-this-town-under-the-mountain-i-hid-a-cat-in-my-house`.

Anime adaptation of the owner's script (narration is the manga; these shots are the film):
baby creeper kid delivers gunpowder in an underground creeper cave village, rescues a wet
cat at the cave mouth with a box (scared the whole time, shown not narrated), hides her,
she escapes into the square, the elder's First Fall grief surfaces, a lost kid player
reclaims his cat, and the kid leaves fish at the gate just in case.
One narration line = one shot. Sets: cave (interior village) and mouth (sunset ledge).
Cuts only at 06 (cave->mouth), 20 (mouth->cave), 83 (cave->mouth gate).
The cat is a real animated cat mob (OcelotModel/CatModel, tail sway, ear flicks, wet shiver, sit);
carried shots use the held fx:cat sprite, the only shot left that needs it.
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
    "kid": {"mob": "creeper", "baby": True, "h": 0.9},
    "mum": {"mob": "creeper", "h": 1.9},
    "elder": {"mob": "creeper", "h": 2.2},
    "adult1": {"mob": "creeper", "h": 1.9},
    "adult2": {"mob": "creeper", "h": 1.9},
    "adult3": {"mob": "creeper", "h": 2.1},
    "playerkid": {"mob": "player", "skin": "wide/itt_red", "h": 2.3, "scale": 1.3},
    # the past player of the First Fall and Elder Hiss's big brother (memory only)
    "pastplayer": {"mob": "player", "skin": "wide/itt_red", "h": 1.9},
    "brother": {"mob": "creeper", "h": 2.1},
    # the cat is a real cat mob; the red skin is the orange cat of the media
    "cat": {"mob": "cat", "variant": "entity/cat/red", "h": 0.62},
}

RAIN = {"storm": {"keys": [[0, 1.0], ["end", 0.9]]}}
CAT = lambda x, z, f=0: {"cat": {"item": "fx:cat", "at": [x, 0, z], "facing": f, "scale": 1.7}}
FLASH = {"flashback": [[0, 1.0], ["end", 1.0]]}


def build_autokey(proj_dir: Path) -> None:
    spots = json.loads((proj_dir / "sets" / "spots.json").read_text(encoding="utf-8"))
    sb = ShotBuilder("in-this-town", cast=CAST, default_set="cave")
    C, M = "cave", "mouth"

    # The old fx:cat marker now lifts into the animated cat mob: a static marker becomes a sitting cat that looks at
    # camera; shots that need the cat on the move pass an explicit "cat" fig (walk/keys) and their own cat acts.
    _add_shot = sb.add_shot
    def add_shot(sid, **kw):
        raw = dict(kw.get("raw") or {})
        fx = raw.get("fxProps")
        made_cat = False
        if isinstance(fx, dict) and "cat" in fx:
            marker = fx["cat"]
            figs = dict(kw.get("figs") or {})
            if "cat" not in figs:
                figs["cat"] = {"at": [float(marker["at"][0]), 0.0, float(marker["at"][2])],
                               "facing": float(marker.get("facing", 0)), "look": "cam"}
                made_cat = True
            kw["figs"] = figs
            rest = {k: v for k, v in fx.items() if k != "cat"}
            if rest:
                raw["fxProps"] = rest
            else:
                raw.pop("fxProps", None)
            kw["raw"] = raw
        if made_cat:
            acts = dict(kw.get("acts") or {})
            if not any(a.get("kind") == "sit" for a in acts.get("cat", [])):
                acts["cat"] = [{"kind": "sit", "f": 0}, *acts.get("cat", [])]
                kw["acts"] = acts
        # Camera azimuths in this builder are signed for the south (+Z) corridor: a west-facing actor
        # (+90) needs a positive relative azimuth and an east-facing actor (-90) a negative one, or
        # cam_director puts the lens on the north/behind side. Flip the small authored angles to match.
        _figs0 = kw.get("figs") or {}
        _subj0 = kw.get("subject")
        _fid0 = None
        if isinstance(_subj0, str):
            _fid0 = _subj0[5:] if _subj0.startswith("face:") else (_subj0[4:].split(",")[0].strip() if _subj0.startswith("two:") else _subj0)
        def _flip(az, facing):
            if isinstance(az, (int, float)) and isinstance(facing, (int, float)) and abs(az) <= 30:
                if facing > 45 and az < 0:
                    return -az
                if facing < -45 and az > 0:
                    return -az
            return az
        _face0 = (_figs0.get(_fid0) or {}).get("facing") if _fid0 else None
        if "azimuth" in kw:
            kw["azimuth"] = _flip(kw["azimuth"], _face0)
        if "azimuth_to" in kw:
            kw["azimuth_to"] = _flip(kw["azimuth_to"], _face0)
        _co = kw.get("cam_overrides")
        if isinstance(_co, dict):
            _co = dict(_co)
            if "shots" in _co:
                _parts = []
                for _p in _co["shots"]:
                    _p = dict(_p)
                    _ps = _p.get("subject")
                    _pf = _face0
                    if isinstance(_ps, dict) and isinstance(_ps.get("facing"), (int, float)):
                        _pf = _ps["facing"]
                    elif isinstance(_ps, str) and _ps in _figs0:
                        _pf = (_figs0.get(_ps) or {}).get("facing", _pf)
                    if "azimuth" in _p:
                        _p["azimuth"] = _flip(_p["azimuth"], _pf)
                    if "azimuthTo" in _p:
                        _p["azimuthTo"] = _flip(_p["azimuthTo"], _pf)
                    if _p.get("move") != "cut" and "blend" not in _p:
                        _p["blend"] = 0.12
                    _parts.append(_p)
                _co["shots"] = _parts
            # Wide shots must track the LIVE subject, not ShotBuilder's static midpoint replacement.
            if kw.get("shot") in ("wide", "two_shot", "establishing", "macro_wide") and isinstance(_subj0, str):
                if "shots" not in _co and "subject" not in _co:
                    _co["subject"] = _subj0
                elif "shots" in _co:
                    _co["shots"] = [{**_p, **({} if "subject" in _p else {"subject": _subj0})} for _p in _co["shots"]]
            kw["cam_overrides"] = _co
        elif kw.get("shot") in ("wide", "two_shot", "establishing", "macro_wide") and isinstance(_subj0, str):
            kw["cam_overrides"] = {"subject": _subj0}
        if not kw.get("cut"):
            kw.setdefault("blend", 0.12)
        _add_shot(sid, **kw)
    sb.add_shot = add_shot

    # 01 Town intro: kid delivering gunpowder through the cave village.
    sb.add_shot("01", set_name=C, subject="kid", shot="wide", azimuth=-18, azimuth_to=-10, fov=60, fov_to=56,
        card="Intro=creeper cave village, kid on gunpowder rounds | Size=wide track | Continuity=kid west-to-east with barrel",
        figs={
            "kid": {"walk": {"via": [[-10.0, 0.0, 4.5], [-4.0, 0.0, 4.4]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
            "mum": {"at": [3.0, 0.0, 2.2], "facing": 100, "look": "kid"},
            "elder": {"at": [-1.0, 0.0, 3.4], "facing": 120, "look": "kid"},
        },
        acts={
            "kid": [{"kind": "wave", "f": 12, "side": "r", "len": 24}, {"kind": "expr", "f": 4, "expr": "happy"}],
            "mum": [{"kind": "wave", "f": 20, "side": "r", "len": 26}],
        },
        props=[{"id": "powder", "item": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 02 Under the mountain (establishing the cave world).
    sb.add_shot("02", set_name=C, subject="kid", shot="wide", azimuth=-14, azimuth_to=-8, fov=62, fov_to=58,
        card="Purpose=under-the-mountain cave world | Size=wide | Continuity=kid continues east past houses",
        figs={
            "kid": {"walk": {"via": [[-4.0, 0.0, 4.4], [2.0, 0.0, 4.3]], "frames": [0, 50]}, "facing": -90, "look": "cam"},
            "adult1": {"at": [-6.0, 0.0, 2.4], "facing": -60, "look": "kid"},
            "adult2": {"at": [5.0, 0.0, 2.4], "facing": 120, "look": "kid"},
        },
        acts={"kid": [{"kind": "bounce", "f": 14, "n": 2, "every": 13, "hop": 0.15}]},
        props=[{"id": "powder", "item": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 03 Delivery route to the cave mouth (west end), meow heard off-screen west.
    sb.add_shot("03", set_name=C, subject="kid", shot="medium", azimuth=16, azimuth_to=10,
        card="Purpose=delivery rounds head west to the mouth | Size=medium tracking | Continuity=kid turns west at the stall",
        figs={
            "kid": {"walk": {"via": [[2.0, 0.0, 4.3], [-8.0, 0.0, 4.4]], "frames": [0, 54]}, "facing": 90, "look": "cam"},
            "adult1": {"at": [-11.0, 0.0, 2.6], "facing": 55, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": 30, "expr": "worried"}]},
        props=[{"id": "powder", "item": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 04 Heard a meow outside: freeze, head turns west.
    sb.add_shot("04", set_name=C, subject="kid", shot="medium", azimuth=14, azimuth_to=10,
        card="Purpose=meow heard, freeze and listen | Size=medium | Continuity=kid stops mid-route, ears... head west",
        figs={"kid": {"at": [-8.0, 0.0, 4.4], "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "shock"}, {"kind": "headShake", "f": "@outside", "len": 20}]},
        props=[{"id": "powder", "item": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 05 Meow meow meow: three quick head-turns west (sub-shot cuts on each meow).
    sb.add_shot("05", set_name=C, subject="kid", shot="reaction_closeup",
        card="Purpose=meow x3, curiosity wins | Size=reaction close-up | Continuity=kid solo west-facing",
        figs={"kid": {"at": [-8.0, 0.0, 4.4], "facing": 70, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "worried"}, {"kind": "headShake", "f": "@meow", "len": 16}]},
        props=[{"id": "powder", "item": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 06 Curious: kid heads out to the mouth. (CUT to mouth)
    sb.add_shot("06", set_name=M, cut=True, subject="kid", shot="wide", azimuth=16, azimuth_to=10, fov=58, fov_to=54,
        card="Purpose=curious, goes to check it out | Size=wide | Continuity=kid exits arch westward to the ledge",
        figs={
            "kid": {"walk": {"via": [[6.0, 0.0, 4.2], [-2.5, 0.0, 3.9]], "frames": [0, 48]}, "facing": 90, "look": "cam"},
            "mum": {"at": [8.0, 0.0, 3.0], "facing": 100, "look": "kid"},
        },
        acts={"kid": [{"kind": "expr", "f": "@curious", "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 07 Tiny cat sitting in the rain.
    sb.add_shot("07", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=tiny wet cat in the rain | Size=medium two-shot kid+cat | Continuity=cat east of kid on the rock",
        figs={
            "kid": {"at": [-3.2, 0.0, 3.9], "facing": -80, "look": "cam"},
        },
        acts={"kid": [{"kind": "headDrop", "f": "@rain", "len": 26}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 08 Shivering, fur all wet (cat close in frame right).
    sb.add_shot("08", set_name=M, subject="kid", shot="three_quarter", azimuth=-12, azimuth_to=-8,
        card="Purpose=shivering wet cat shown close | Size=medium | Continuity=kid leans in, hands hovering",
        figs={"kid": {"at": [-3.2, 0.0, 3.9], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@wet", "target": [-1.0, 0.5, 3.0], "len": 30}],
              "cat": [{"kind": "sit", "f": 0}, {"kind": "twitch", "f": "@wet", "len": 70}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-2.1, 0.35, 3.45], "facing": 0, "h": 1.3, "min_d": 6.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.06}], "open": False})

    # 09 Cats scare creepers: whole body shaking (step back).
    sb.add_shot("09", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=scared of cats, body shaking | Size=medium | Continuity=kid steps back east from the cat",
        figs={"kid": {"walk": {"via": [[-3.2, 0.0, 3.9], [-1.6, 0.0, 4.3]], "frames": [0, 34]}, "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@scare", "expr": "worried"}, {"kind": "headShake", "f": "@shaking", "len": 28}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 10 Wanted to run back inside (retreat east a step, stops).
    sb.add_shot("10", set_name=M, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=wants to run back inside | Size=medium | Continuity=kid retreats toward arch, stops",
        figs={"kid": {"walk": {"via": [[-1.6, 0.0, 4.3], [0.5, 0.0, 4.4]], "frames": [0, 32]}, "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "headDrop", "f": "@inside", "len": 26}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 11 Cold and wet, she needed help (kid turns back west).
    sb.add_shot("11", set_name=M, subject="kid", shot="medium", azimuth=14, azimuth_to=10,
        card="Purpose=cold wet cat needs help, he goes back | Size=medium | Continuity=kid turns west again",
        figs={"kid": {"walk": {"via": [[0.5, 0.0, 4.4], [-0.4, 0.0, 4.1]], "frames": [0, 34]}, "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@help", "target": [-1.0, 0.5, 3.0], "len": 28}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 12 Too scared to get close (hovering hands, shrink back).
    sb.add_shot("12", set_name=M, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=too scared to get close | Size=medium | Continuity=kid hovering reach, pulling back",
        figs={"kid": {"at": [-0.4, 0.0, 4.1], "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@close", "target": [-1.0, 0.5, 3.0], "len": 36}, {"kind": "headShake", "f": "@scared", "len": 22}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 13 Idea! (excited spark)
    sb.add_shot("13", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=idea spark | Size=face close-up | Continuity=solo kid, badge pops",
        figs={"kid": {"at": [-0.4, 0.0, 4.1], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@idea", "expr": "excited"}, {"kind": "badge", "f": "@idea", "len": 26, "badge": "!"}]},
        raw=RAIN,
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 14 Runs back to his house in the cave (north into the mouth arch).
    sb.add_shot("14", set_name=M, subject="kid", shot="wide", azimuth=16, azimuth_to=10,
        card="Purpose=runs back inside for a box | Size=wide tracking | Continuity=kid sprints north into the dark arch",
        figs={"kid": {"walk": {"via": [[-0.4, 0.0, 4.1], [6.6, 0.0, 4.0], [7.2, 0.0, -3.4]], "frames": [0, 46]}, "facing": -90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "excited"}]},
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 15 Finds a big box at home (cave interior, kid house front).
    sb.add_shot("15", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-8,
        card="Purpose=found a big box at home | Size=medium | Continuity=kid at his house doorway west end",
        figs={"kid": {"walk": {"via": [[-8.0, 0.0, 4.4], [-12.5, 0.0, 3.4]], "frames": [0, 38]}, "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@box", "target": [-14.0, 0.8, 3.0], "len": 26}, {"kind": "expr", "f": "@found", "expr": "happy"}]},
        props=[{"id": "box", "block": "barrel", "at": [-14.0, 0.0, 3.0], "facing": 0}],
        cam_overrides={"shots": [{"shot": "medium", "move": "cut", "subject": "kid", "start": 0, "end": 2, "azimuth": 14, "azimuthTo": 14, "fov": 46, "fovTo": 46}, {"shot": "medium", "subject": "kid", "start": 2, "azimuth": 14, "azimuthTo": 8, "fov": 46, "fovTo": 42}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 16 Runs back outside, rain still falling (out of the arch, then west).
    sb.add_shot("16", set_name=M, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10,
        card="Purpose=runs back outside with the box | Size=wide tracking | Continuity=kid emerges from the arch and turns west",
        figs={"kid": {"walk": {"via": [[7.2, 0.0, -3.0], [7.0, 0.0, 1.6], [-2.8, 0.0, 3.9]], "frames": [0, 50]}, "facing": 90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "excited"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 17 Pushes the box onto its side in front of the cat.
    sb.add_shot("17", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=box tipped on its side for the cat | Size=medium | Continuity=box down at cat's rock",
        figs={"kid": {"at": [-3.0, 0.0, 3.9], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "place", "f": "@side", "target": [-2.0, 0.4, 3.3], "len": 26}]},
        props=[{"id": "box", "block": "barrel", "at": [-2.0, 0.0, 3.3], "facing": 90}],
        raw={**RAIN, "fxProps": CAT(-1, 3)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 18 Cat just walked in. Cats love boxes.
    sb.add_shot("18", set_name=M, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat walks into the box herself | Size=medium | Continuity=cat crosses the ledge into the box mouth",
        acts={"kid": [{"kind": "expr", "f": "@walked", "expr": "happy"}, {"kind": "bounce", "f": "@love", "n": 2, "every": 12, "hop": 0.18}],
              "cat": [{"kind": "sit", "f": "@love"}]},
        figs={
            "kid": {"at": [-3.0, 0.0, 3.9], "facing": -80, "look": "cam"},
            "cat": {"walk": {"via": [[-0.9, 0.0, 3.7], [-1.6, 0.0, 3.95]], "frames": [8, 34]}, "facing": 90, "look": "cam"},
        },
        props=[{"id": "box", "block": "barrel", "at": [-2.0, 0.0, 3.3], "facing": 90}],
        raw={**RAIN},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [-2.4, 0.35, 3.6], "facing": 0, "h": 1.3, "min_d": 4.8}, "azimuth": -12, "azimuthTo": 8, "fov": 46, "fovTo": 42}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 19 Lid nudged shut fast (box held, cat hidden inside).
    sb.add_shot("19", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=lid shut fast before she escapes | Size=medium | Continuity=kid hands on box lid",
        figs={"kid": {"at": [-3.0, 0.0, 3.9], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@shut", "target": [-2.0, 0.9, 3.3], "len": 28}, {"kind": "expr", "f": "@shut", "expr": "worried"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw=RAIN,
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 20 (CUT BACK TO CAVE) Kid pushes the box home through the west tunnel.
    sb.add_shot("20", set_name=C, cut=True, subject="kid", shot="wide", azimuth=-14, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=pushing the box home through the tunnel | Size=wide tracking | Continuity=box at his hands, west to east",
        figs={"kid": {"walk": {"via": [[-16.0, 0.0, 4.3], [-9.0, 0.0, 4.4]], "frames": [0, 48]}, "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 21 Faint meow from inside the box.
    sb.add_shot("21", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=faint meow from the box, kid freezes | Size=medium | Continuity=kid stops mid-street, box in hands",
        figs={"kid": {"at": [-8.0, 0.0, 4.4], "facing": -85, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@meow", "expr": "shock"}, {"kind": "headShake", "f": "@faint", "len": 20}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:kid@0-2"]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 22 Elder Hiss turns around. He saw me. He saw the box.
    sb.add_shot("22", set_name=C, subject="elder", shot="wide", azimuth=16, azimuth_to=10, fov=58, fov_to=54,
        card="Purpose=elder notices kid and box | Size=wide tracking | Continuity=elder turns west toward kid",
        figs={
            "elder": {"walk": {"via": [[2.0, 0.0, 3.4], [-4.0, 0.0, 3.6]], "frames": [0, 40]}, "facing": 90, "look": "kid"},
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@turned", "expr": "worried"}],
            "kid": [{"kind": "expr", "f": "@saw", "expr": "shock"}],
        },
        raw={"tags": ["ignore:elder@0-2"]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 16, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 23 "What's in the box?" (held wide two-shot)
    sb.add_shot("23", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=elder interrogates the box | Size=held wide two-shot | Continuity=elder east pointing west at box",
        figs={
            "elder": {"at": [-4.0, 0.0, 3.6], "facing": 85, "look": "kid"},
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "point", "f": "@box", "target": [-8.0, 1.0, 4.4], "len": 28}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-6.0, 0.7, 4.0], "facing": 0, "h": 2.2, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 24 "Gunpowder! Lots and lots of gunpowder!"
    sb.add_shot("24", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=kid's gunpowder excuse | Size=medium | Continuity=kid presenting the box east to elder",
        figs={
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
            "elder": {"at": [-4.0, 0.0, 3.6], "facing": 85, "look": "kid"},
        },
        acts={"kid": [{"kind": "present", "f": "@gunpowder", "len": 30}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 25 "Gunpowder doesn't meow."
    sb.add_shot("25", set_name=C, subject="elder", shot="three_quarter", azimuth=14, azimuth_to=10,
        card="Purpose=elder deadpans the contradiction | Size=medium | Continuity=elder west-facing, kid with box",
        figs={
            "elder": {"at": [-4.0, 0.0, 3.6], "facing": 85, "look": "kid"},
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "headShake", "f": "@meow", "len": 26}, {"kind": "point", "f": 10, "target": [-8.0, 1.0, 4.4], "len": 22}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:elder@0-2"]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 26 "It's the wind... through the air holes."
    sb.add_shot("26", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=air-holes excuse | Size=medium | Continuity=kid tapping the box side toward elder",
        figs={
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
            "elder": {"at": [-4.0, 0.0, 3.6], "facing": 85, "look": "kid"},
        },
        acts={"kid": [{"kind": "reach", "f": "@holes", "target": [-7.6, 1.0, 4.4], "len": 28}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"tags": ["ignore:kid@0-2"]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 27 Stare... then slowly walked away.
    sb.add_shot("27", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=the long stare, then release | Size=held wide two-shot | Continuity=elder exits west after staring",
        figs={
            "elder": {"walk": {"via": [[-4.0, 0.0, 3.6], [-10.0, 0.0, 3.2]], "frames": [28, 64]}, "facing": 85, "look": "kid"},
            "kid": {"at": [-8.0, 0.0, 4.4], "facing": -80, "look": "elder"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@stared", "expr": "worried"}, {"kind": "headDrop", "f": "@slowly", "len": 24}],
            "kid": [{"kind": "expr", "f": "@stared", "expr": "worried"}],
        },
        raw={"tags": ["ignore:elder@0-2", "exit:elder@50-end"]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-6.0, 0.7, 4.0], "facing": 0, "h": 2.2, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 28 Rushed home, box pushed under the bed.
    sb.add_shot("28", set_name=C, subject="kid", shot="wide", azimuth=14, azimuth_to=10,
        card="Purpose=rushing the box home under the bed | Size=wide tracking | Continuity=kid sprints west to his house",
        figs={"kid": {"walk": {"via": [[-8.0, 0.0, 4.4], [-12.5, 0.0, 3.2]], "frames": [0, 44]}, "facing": 90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "box", "block": "barrel", "heldBy": "kid"}],
        raw={"held": {"kid": [{"f": 0, "item": "box"}, {"f": 58, "item": None}]}},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": 14, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 29 Lid nudged open; cat curled up beside him.
    sb.add_shot("29", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=lid open, cat curled beside him | Size=medium | Continuity=bed nook at kishouse front",
        figs={"kid": {"at": [-12.8, 0.0, 3.0], "facing": 90, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@open", "target": [-14.0, 0.8, 3.0], "len": 28}, {"kind": "expr", "f": "@curled", "expr": "happy"}]},
        props=[{"id": "box", "block": "barrel", "at": [-14.0, 0.0, 3.0], "facing": 0}],
        raw={"fxProps": CAT(-12.2, 2.6)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 30 Mum counting fish for breakfast.
    sb.add_shot("30", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=mum counting fish at breakfast | Size=medium | Continuity=mum at fish barrel, kid house west bg",
        figs={"mum": {"walk": {"via": [[6.0, 0.0, 3.0], [3.6, 0.0, 2.4]], "frames": [0, 36]}, "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "point", "f": "@counting", "target": [2.5, 0.9, 1.3], "len": 24}]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 31 One was missing.
    sb.add_shot("31", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=one fish missing | Size=medium | Continuity=mum staring into the barrel",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "point", "f": "@missing", "target": [2.5, 0.9, 1.3], "len": 26}, {"kind": "expr", "f": "@missing", "expr": "worried"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 32 Another fish gone (next morning).
    sb.add_shot("32", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=another fish gone | Size=medium | Continuity=same barrel, mum drooping",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "headDrop", "f": "@gone", "len": 28}, {"kind": "expr", "f": "@gone", "expr": "worried"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 33 Another one disappeared.
    sb.add_shot("33", set_name=C, subject="mum", shot="reaction_closeup",
        card="Purpose=third fish gone, suspicion rising | Size=reaction close-up | Continuity=mum solo, barrel edge frame",
        figs={"mum": {"at": [3.6, 0.0, 2.4], "facing": 30, "look": "cam"}},
        acts={"mum": [{"kind": "headDrop", "f": "@disappeared", "len": 28}, {"kind": "expr", "f": "@disappeared", "expr": "worried"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 34 Mum started getting suspicious (confronts the kid's doorway).
    sb.add_shot("34", set_name=C, subject="two:mum,kid", shot="two_shot",
        card="Purpose=mum suspicious, confronts kid | Size=held wide two-shot | Continuity=mum east pointing west at kid",
        figs={
            "mum": {"at": [3.4, 0.0, 2.4], "facing": 54, "look": "kid"},
            "kid": {"at": [2.0, 0.0, 3.4], "facing": 80, "look": "mum"},
        },
        acts={
            "mum": [{"kind": "point", "f": "@suspicious", "target": [2.0, 1.0, 3.4], "len": 26}],
            "kid": [{"kind": "headDrop", "f": "@suspicious", "len": 26}],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [2.6, 0.7, 2.9], "facing": 0, "h": 2.0, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 35 Mum sets a trap beside the fish barrel.
    sb.add_shot("35", set_name=C, subject="mum", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=setting the crate trap | Size=wide | Continuity=mum walks to the crate frame east of barrel",
        figs={"mum": {"walk": {"via": [[3.4, 0.0, 2.4], [7.5, 0.0, 3.4]], "frames": [0, 40]}, "facing": -90, "look": "cam"}},
        acts={"mum": [{"kind": "place", "f": "@trap", "target": [7.0, 1.0, 0.5], "len": 28}]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 36 Fish under the raised crate; she waits.
    sb.add_shot("36", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=fish under crate, waiting | Size=medium | Continuity=mum crouched... leaning watch at crate east side",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "headDrop", "f": "@waited", "len": 30}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 37 CLANG!
    sb.add_shot("37", set_name=C, subject="mum", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=CLANG, trap springs | Size=medium | Continuity=mum jolts upright at crate",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "expr", "f": "@clang", "expr": "shock"}, {"kind": "armsUp", "f": "@clang", "len": 22}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        raw={"fxProps": CAT(7, 0.5)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 38 Loud noise woke the kid.
    sb.add_shot("38", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=noise wakes the kid | Size=medium | Continuity=kid bolts upright at his doorway",
        figs={"kid": {"at": [-12.5, 0.0, 3.0], "facing": -60, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@noise", "expr": "shock"}, {"kind": "armsUp", "f": "@woke", "len": 24}]},
        raw={"tags": ["ignore:kid@0-2"]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 39 Mum standing beside the trap; kid hurries in from west.
    sb.add_shot("39", set_name=C, subject="mum", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=mum beside sprung trap, kid arriving | Size=wide | Continuity=mum east at crate, kid west entering",
        figs={
            "mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": "cam"},
            "kid": {"walk": {"via": [[-12.5, 0.0, 3.2], [-6.0, 0.0, 3.6]], "frames": [0, 44]}, "facing": -90, "look": "mum", "gait": "run"},
        },
        acts={"mum": [{"kind": "expr", "f": 8, "expr": "worried"}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        raw={"fxProps": CAT(7, 0.5), "tags": ["ignore:mum@0-2"]},
        compose={"see": [{"id": "mum", "f": [6, "end"]}], "open": False})

    # 40 Crate shaking.
    sb.add_shot("40", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=crate shaking with something inside | Size=medium | Continuity=mum leaning in at crate",
        figs={"mum": {"at": [7.5, 0.0, 3.4], "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "headShake", "f": "@shaking", "len": 28}, {"kind": "reach", "f": "@shaking", "target": [7.0, 0.8, 0.5], "len": 24}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        raw={"fxProps": CAT(7, 0.5)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 41 Mum backed away.
    sb.add_shot("41", set_name=C, subject="mum", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=mum backs away from the crate | Size=medium | Continuity=mum retreats east, facing crate",
        figs={"mum": {"walk": {"via": [[7.5, 0.0, 3.4], [9.5, 0.0, 3.8]], "frames": [0, 30]}, "facing": 90, "look": "cam"}},
        acts={"mum": [{"kind": "backWalk", "f": 0, "len": 30}, {"kind": "expr", "f": 6, "expr": "worried"}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        raw={"fxProps": CAT(7, 0.5)},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 42 Something small scratching underneath.
    sb.add_shot("42", set_name=C, subject="mum", shot="wide",
        card="Purpose=scratching under the crate | Size=wide held | Continuity=crate centre, mum right edge",
        figs={
            "mum": {"at": [9.5, 0.0, 3.8], "facing": 95, "look": "cam"},
            "kid": {"walk": {"via": [[-6.0, 0.0, 3.6], [0.0, 0.0, 4.0]], "frames": [0, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"mum": [{"kind": "headDrop", "f": "@scratching", "len": 26}]},
        props=[{"id": "fish", "item": "cod", "at": [7.0, 0.0, 0.5], "facing": 0}],
        raw={"fxProps": CAT(7, 0.5)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [7.2, 0.7, 3.0], "facing": 0, "h": 2.0, "min_d": 10.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 43 Then— (held breath)
    sb.add_shot("43", set_name=C, subject="mum", shot="reaction_closeup",
        card="Purpose=held breath before the reveal | Size=reaction close-up | Continuity=mum solo frozen",
        figs={"mum": {"at": [9.5, 0.0, 3.8], "facing": 20, "look": "cam"}},
        acts={"mum": [{"kind": "expr", "f": "@then", "expr": "shock"}]},
        compose={"see": [{"id": "mum", "f": [4, "end"]}], "open": False})

    # 44 Cat shot out of the trap, bolted through the doorway.
    sb.add_shot("44", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=cat bolts out, kid gives chase west-to-east | Size=wide tracking | Continuity=cat east out of the trap, kid behind",
        figs={
            "kid": {"walk": {"via": [[-2.0, 0.0, 3.8], [5.0, 0.0, 4.2]], "frames": [0, 48]}, "facing": -90, "look": "cam", "gait": "run"},
            "mum": {"at": [12.0, 0.0, 3.2], "facing": 95, "look": "kid"},
            "cat": {"walk": {"via": [[7.4, 0.0, 0.5], [6.9, 0.0, 3.8], [9.4, 0.0, 3.9]], "frames": [4, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "expr", "f": "@shot", "expr": "shock"}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 45 Chased after her through the tunnels.
    sb.add_shot("45", set_name=C, subject="kid", shot="medium", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=chase through the tunnels | Size=wide tracking | Continuity=kid east, cat stretching her lead east",
        figs={
            "kid": {"walk": {"via": [[5.0, 0.0, 4.2], [12.0, 0.0, 4.3]], "frames": [0, 52]}, "facing": -90, "look": "cam", "gait": "run"},
            "cat": {"walk": {"via": [[9.4, 0.0, 3.9], [13.4, 0.0, 4.2]], "frames": [0, 44]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "reach", "f": "@chased", "target": [14.0, 0.8, 4.2], "len": 24}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 46 She ran straight into the village square.
    sb.add_shot("46", set_name=C, subject="kid", shot="wide",
        card="Purpose=into the square, cat centre stage | Size=held wide | Continuity=cat skids to a stop centre, kid entering west",
        figs={
            "kid": {"walk": {"via": [[2.0, 0.0, 4.0], [3.8, 0.0, 4.2]], "frames": [0, 42]}, "facing": -90, "look": "cam", "gait": "run"},
            "mum": {"at": [5.0, 0.0, 2.6], "facing": -100, "look": "cam"},
            "cat": {"walk": {"via": [[13.4, 0.0, 4.2], [10.0, 0.0, 4.2]], "frames": [0, 30]}, "facing": 90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "expr", "f": "@square", "expr": "shock"}], "cat": [{"kind": "sit", "f": 32}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.3, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 12.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 47 One creeper spotted her.
    sb.add_shot("47", set_name=C, subject="adult1", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=first creeper spots the cat | Size=medium | Continuity=adult1 west pointing east at cat",
        figs={
            "adult1": {"walk": {"via": [[-8.0, 0.0, 2.5], [4.0, 0.0, 3.6]], "frames": [0, 40]}, "facing": -90, "look": "cam"},
            "kid": {"walk": {"via": [[3.8, 0.0, 4.2], [2.4, 0.0, 3.0]], "frames": [0, 30]}, "facing": 125, "look": "adult1"},
        },
        acts={"adult1": [{"kind": "point", "f": "@spotted", "target": [10.0, 0.5, 4.2], "len": 28}, {"kind": "expr", "f": "@spotted", "expr": "shock"}]},
        raw={"fxProps": CAT(10, 4.2, 90)},
        compose={"see": [{"id": "adult1", "f": [6, "end"]}], "open": False})

    # 48 Then another.
    sb.add_shot("48", set_name=C, subject="adult2", shot="medium", azimuth=14, azimuth_to=10,
        card="Purpose=second creeper spots her | Size=medium | Continuity=adult2 east pointing west at cat",
        figs={
            "adult2": {"at": [12.0, 0.0, 3.0], "facing": 95, "look": "cam"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -70, "look": "adult2"},
        },
        acts={"adult2": [{"kind": "point", "f": "@another", "target": [10.0, 0.5, 4.2], "len": 26}, {"kind": "expr", "f": "@another", "expr": "shock"}]},
        raw={"fxProps": CAT(10, 4.2, -90), "tags": ["ignore:adult2@0-2"]},
        compose={"see": [{"id": "adult2", "f": [4, "end"]}], "open": False})

    # 49 Suddenly the whole village went into panic!
    sb.add_shot("49", set_name=C, subject="kid", shot="wide",
        card="Purpose=village panic, adults scatter | Size=held wide | Continuity=cat calm centre, creepers fleeing edges",
        figs={
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "cam"},
            "adult1": {"walk": {"via": [[4.0, 0.0, 3.6], [-9.0, 0.0, 3.2]], "frames": [0, 44]}, "facing": 90, "look": "cam", "gait": "run"},
            "adult2": {"walk": {"via": [[12.0, 0.0, 3.0], [16.0, 0.0, 3.4]], "frames": [4, 48]}, "facing": -90, "look": "cam", "gait": "run"},
            "mum": {"walk": {"via": [[5.4, 0.0, 2.8], [4.0, 0.0, 2.3]], "frames": [8, 48]}, "facing": 160, "look": "cam", "gait": "run"},
        },
        acts={
            "adult1": [{"kind": "panicJump", "f": "@panic", "n": 3, "every": 12, "hop": 0.3}],
            "adult2": [{"kind": "panicJump", "f": "@panic", "n": 3, "every": 12, "hop": 0.3}],
            "kid": [{"kind": "expr", "f": "@panic", "expr": "shock"}],
        },
        raw={"fxProps": CAT(10, 4.2, -90), "tags": ["ignore:kid@0-2"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [3.0, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 50 Doors slammed, windows closed, lockdown.
    sb.add_shot("50", set_name=C, subject="adult1", shot="wide",
        card="Purpose=doors slam, village lockdown | Size=wide held | Continuity=house row doors slamming, adults ducking in",
        figs={
            "adult1": {"walk": {"via": [[-9.0, 0.0, 3.2], [-12.0, 0.0, 2.3]], "frames": [0, 36]}, "facing": 150, "look": "cam"},
            "adult2": {"walk": {"via": [[16.0, 0.0, 3.4], [13.0, 0.0, 2.3]], "frames": [4, 40]}, "facing": 170, "look": "cam"},
            "mum": {"at": [4.0, 0.0, 2.3], "facing": 160, "look": "cam"},
        },
        acts={
            "adult1": [{"kind": "headDrop", "f": "@slammed", "len": 24}],
            "mum": [{"kind": "headDrop", "f": "@closed", "len": 24}],
        },
        raw={"doors": [
            {"at": [-12, 0, 0], "hinge": "-x", "opens": "+z", "open": [[0, 1], [16, 0], ["end", 0]]},
            {"at": [-4, 0, 0], "hinge": "-x", "opens": "+z", "open": [[4, 1], [20, 0], ["end", 0]]},
            {"at": [4, 0, 0], "hinge": "-x", "opens": "+z", "open": [[8, 1], [24, 0], ["end", 0]]},
            {"at": [13, 0, 0], "hinge": "-x", "opens": "+z", "open": [[12, 1], [28, 0], ["end", 0]]},
        ], "fxProps": CAT(10, 4.2, -90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [-9.5, 0.7, 2.6], "facing": 0, "h": 2.0, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "adult1", "f": [6, "end"]}], "open": False})

    # 51 Even the biggest creepers were hiding (adult3 behind barrels).
    sb.add_shot("51", set_name=C, subject="adult3", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=biggest creeper hiding behind barrels | Size=medium | Continuity=adult3 peeking west at cat",
        figs={
            "adult3": {"at": [10.5, 0.0, 2.6], "facing": 100, "look": "cam"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "adult3"},
        },
        acts={
            "adult3": [{"kind": "headDrop", "f": "@hiding", "len": 34}, {"kind": "expr", "f": "@hiding", "expr": "worried"}],
        },
        raw={"fxProps": CAT(10, 4.2, 90)},
        compose={"see": [{"id": "adult3", "f": [4, "end"]}], "open": False})

    # 52 Elder Hiss slowly approached.
    sb.add_shot("52", set_name=C, subject="elder", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=elder approaches the cat slowly | Size=wide tracking | Continuity=elder east toward cat at barrels",
        figs={
            "elder": {"walk": {"via": [[-4.0, 0.0, 3.4], [8.0, 0.0, 4.0]], "frames": [0, 52]}, "facing": -90, "look": "cam"},
            "kid": {"walk": {"via": [[3.8, 0.0, 4.2], [3.2, 0.0, 3.1]], "frames": [0, 44]}, "facing": 140, "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": 10, "expr": "worried"}]},
        raw={"fxProps": CAT(10, 4.2, 90), "tags": ["ignore:elder@0-2"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 53 Stick nudged forward with his head.
    sb.add_shot("53", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=stick nudged forward with his head | Size=medium | Continuity=elder leaning to stick toward cat",
        figs={
            "elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "headDrop", "f": "@stick", "len": 30}, {"kind": "reach", "f": "@forward", "target": [10.0, 0.5, 4.2], "len": 28}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 54 Poke the cat from a safe distance (two-shot elder+cat).
    sb.add_shot("54", set_name=C, subject="elder", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=poking the cat from a safe distance | Size=medium two-shot | Continuity=stick extended east to cat",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"}},
        acts={"elder": [{"kind": "reach", "f": "@poke", "target": [10.0, 0.5, 4.2], "len": 30}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "three_quarter", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 55 The cat turned around.
    sb.add_shot("55", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat turns to face the elder | Size=medium | Continuity=elder frozen, cat now facing him",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": -85, "look": "cam"}},
        acts={"elder": [{"kind": "expr", "f": "@turned", "expr": "worried"}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"fxProps": CAT(10, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [9.0, 0.5, 4.1], "facing": 0, "h": 1.8, "min_d": 6.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 56 MEOW!
    sb.add_shot("56", set_name=C, subject="elder", shot="reaction_closeup",
        card="Purpose=MEOW! elder reaction | Size=reaction close-up | Continuity=solo elder face",
        figs={"elder": {"at": [8.0, 0.0, 4.0], "facing": 5, "look": "cam"}},
        acts={"elder": [{"kind": "expr", "f": "@meow", "expr": "shock"}]},
        raw={"fxProps": CAT(10, 4.2, 0)},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 57 Elder dropped the stick and ran!
    sb.add_shot("57", set_name=C, subject="elder", shot="wide", azimuth=16, azimuth_to=10, fov=58, fov_to=54,
        card="Purpose=stick dropped, elder bolts west | Size=wide tracking | Continuity=stick falls at cat's feet",
        figs={
            "elder": {"walk": {"via": [[8.0, 0.0, 4.0], [-6.0, 0.0, 4.2]], "frames": [0, 46]}, "facing": 90, "look": "cam", "gait": "run"},
            "kid": {"at": [3.8, 0.0, 4.2], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "expr", "f": "@dropped", "expr": "shock"}]},
        props=[{"id": "stick", "item": "stick", "heldBy": "elder"}],
        raw={"held": {"elder": [{"f": 0, "item": "stick"}, {"f": "@dropped", "item": None}]},
             "items": [{"item": "stick", "from": [8.6, 1.0, 4.2], "land": [9.2, 0.05, 4.2], "f": "@dropped", "dur": 8}],
             "fxProps": CAT(10, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 16, "azimuthTo": 10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 58 Cat just sat there licking her paw; kid arrives.
    sb.add_shot("58", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat unbothered, licking paw; kid approaches | Size=medium | Continuity=kid arrives west of cat",
        figs={
            "kid": {"walk": {"via": [[3.8, 0.0, 4.2], [8.8, 0.0, 4.3]], "frames": [0, 40]}, "facing": -90, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": "@sat", "expr": "happy"}]},
        raw={"fxProps": CAT(10, 4.2, 0), "tags": ["ignore:kid@0-4"]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 59 Every creeper watching from their windows.
    sb.add_shot("59", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers watching from doorways/windows | Size=held wide | Continuity=house row north, kid+cat east",
        figs={
            "kid": {"at": [8.8, 0.0, 4.3], "facing": -80, "look": "cam"},
            "adult1": {"at": [-12.0, 0.0, 2.3], "facing": -60, "look": "cam"},
            "mum": {"at": [4.0, 0.0, 2.3], "facing": -80, "look": "cam"},
            "adult2": {"at": [13.0, 0.0, 2.3], "facing": 95, "look": "cam"},
            "cat": {"at": [10.5, 0.0, 4.2], "facing": -90, "look": "cam"},
        },
        acts={
            "adult1": [{"kind": "headDrop", "f": 10, "len": 24}],
            "mum": [{"kind": "expr", "f": 8, "expr": "worried"}],
        },
        raw={"fxProps": CAT(10, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.5, 0.7, 3.8], "facing": 0, "h": 2.0, "min_d": 14.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 60 Scared too, but I knew she wouldn't hurt anyone.
    sb.add_shot("60", set_name=C, subject="kid", shot="face_closeup",
        card="Purpose=scared but certain she is kind | Size=face close-up | Continuity=solo kid look cam",
        figs={"kid": {"at": [8.8, 0.0, 4.3], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@scared", "expr": "worried"}, {"kind": "expr", "f": "@hurt", "expr": "happy"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 61 Slowly walked toward her.
    sb.add_shot("61", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=slow walk toward the cat | Size=medium tracking | Continuity=kid east, cat ahead east",
        figs={"kid": {"walk": {"via": [[8.8, 0.0, 4.3], [10.8, 0.0, 4.25]], "frames": [0, 40]}, "facing": -90, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": 6, "expr": "worried"}]},
        raw={"fxProps": CAT(12, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [10.6, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 6.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48, "headroom": 0.3}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 62 Legs shaking, nudged a fish onto the ground.
    sb.add_shot("62", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=shaking legs, fish nudged down | Size=medium | Continuity=kid offers fish east to cat",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "reach", "f": "@nudged", "target": [11.8, 0.3, 4.2], "len": 28}, {"kind": "expr", "f": "@shaking", "expr": "worried"}]},
        props=[{"id": "fishhand", "item": "cod", "heldBy": "kid"}],
        raw={"held": {"kid": [{"f": 0, "item": "fishhand"}, {"f": "@nudged", "item": None}]},
             "items": [{"item": "cod", "from": [11.2, 0.8, 4.2], "land": [11.8, 0.05, 4.2], "f": "@nudged", "dur": 8}],
             "fxProps": CAT(12, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.4, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 6.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 63 She walked over and started eating.
    sb.add_shot("63", set_name=C, subject="two:kid,adult1", shot="two_shot",
        card="Purpose=cat eats the fish beside him | Size=held wide two-shot | Continuity=kid west, cat east at fish",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"},
            "adult1": {"at": [9.2, 0.0, 3.4], "facing": -100, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": "@eating", "expr": "happy"}],
              "cat": [{"kind": "sniff", "f": "@eating", "len": 44}]},
        props=[{"id": "fishbowl", "item": "cod", "at": [11.8, 0.0, 4.2], "facing": 0}],
        raw={"fxProps": CAT(12.1, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [11.2, 0.7, 4.2], "facing": 0, "h": 1.6, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 64 Cat rubbed her head against his side.
    sb.add_shot("64", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=head rub against his side | Size=medium | Continuity=cat east touching his side",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@rubbed", "expr": "happy_tears"}]},
        raw={"fxProps": CAT(11.6, 4.2, 90)},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [11.2, 0.5, 4.2], "facing": 0, "h": 1.4, "min_d": 5.5}, "azimuth": -12, "azimuthTo": 8, "fov": 50, "fovTo": 46}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 65 Curled up beside his feet.
    sb.add_shot("65", set_name=C, subject="kid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat curled up beside his feet | Size=medium | Continuity=kid seated, cat at his feet south",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -30, "look": "cam"}},
        acts={"kid": [{"kind": "sit", "f": 16, "len": 56}, {"kind": "expr", "f": "@curled", "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 66 I didn't run. I just stood there.
    sb.add_shot("66", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=standing still, not running | Size=medium | Continuity=kid upright, cat at feet",
        figs={"kid": {"at": [10.8, 0.0, 4.25], "facing": -10, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@stood", "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 67 One by one, creepers peeking outside.
    sb.add_shot("67", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers peeking out one by one | Size=held wide | Continuity=doorway figures emerging north row",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": -80, "look": "cam"},
            "adult1": {"walk": {"via": [[-12.0, 0.0, 2.3], [-12.0, 0.0, 2.8]], "frames": [0, 40]}, "facing": -80, "look": "cam"},
            "mum": {"walk": {"via": [[4.0, 0.0, 2.3], [4.0, 0.0, 2.8]], "frames": [8, 44]}, "facing": -80, "look": "cam"},
            "adult2": {"walk": {"via": [[13.0, 0.0, 2.3], [13.0, 0.0, 2.8]], "frames": [16, 48]}, "facing": -100, "look": "cam"},
        },
        acts={"kid": [{"kind": "expr", "f": 10, "expr": "happy"}]},
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.8, 0.7, 3.8], "facing": 0, "h": 2.0, "min_d": 14.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 68 Some even stepped out of their houses.
    sb.add_shot("68", set_name=C, subject="kid", shot="wide",
        card="Purpose=creepers step out into the street | Size=held wide | Continuity=adults south into the lane",
        figs={
            "kid": {"at": [10.8, 0.0, 4.25], "facing": 80, "look": "mum"},
            "adult1": {"walk": {"via": [[-12.0, 0.0, 2.8], [-12.0, 0.0, 4.0]], "frames": [0, 36]}, "facing": -80, "look": "cam"},
            "mum": {"walk": {"via": [[4.0, 0.0, 2.8], [4.0, 0.0, 4.0]], "frames": [4, 40]}, "facing": -80, "look": "cam"},
            "adult2": {"walk": {"via": [[13.0, 0.0, 2.8], [13.0, 0.0, 4.0]], "frames": [8, 44]}, "facing": -100, "look": "cam"},
        },
        acts={
            "mum": [{"kind": "nod", "f": "@stepped", "len": 20}],
            "kid": [{"kind": "expr", "f": "@stepped", "expr": "happy"}],
        },
        raw={"fxProps": CAT(11.5, 4.6, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.8, 0.7, 3.8], "facing": 0, "h": 2.0, "min_d": 14.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 69 Elder wasn't convinced.
    sb.add_shot("69", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=elder unconvinced | Size=medium | Continuity=elder at bell front, arms crossed energy",
        figs={"elder": {"at": [0.0, 0.0, 3.4], "facing": 10, "look": "cam"}},
        acts={"elder": [{"kind": "headShake", "f": "@convinced", "len": 28}, {"kind": "expr", "f": "@convinced", "expr": "worried"}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 70 He rang the big bell.
    sb.add_shot("70", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=ringing the big bell | Size=medium | Continuity=elder reaching up to the bell rope point",
        figs={"elder": {"at": [0.0, 0.0, 3.4], "facing": 160, "look": "cam"}},
        acts={"elder": [{"kind": "reach", "f": "@bell", "target": [spots["bell_at"][0], spots["bell_at"][1] - 1.5, spots["bell_at"][2]], "len": 30}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 71 Everyone gathered, keeping distance from the cat.
    sb.add_shot("71", set_name=C, subject="elder", shot="wide",
        card="Purpose=gathered at a distance from the cat | Size=held wide | Continuity=arc of creepers west, cat east",
        figs={
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -40, "look": "cam"},
            "adult1": {"at": [-3.0, 0.0, 3.6], "facing": -70, "look": "cam"},
            "mum": {"at": [5.0, 0.0, 3.2], "facing": -90, "look": "cam"},
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "elder"},
        },
        acts={"elder": [{"kind": "present", "f": "@gathered", "len": 26}]},
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [4.0, 0.7, 4.0], "facing": 0, "h": 2.0, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 72 He told us about the First Fall.
    sb.add_shot("72", set_name=C, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=telling the First Fall | Size=medium | Continuity=elder presenting to the gathered creepers",
        figs={"elder": {"at": [2.0, 0.0, 3.6], "facing": -20, "look": "cam"}},
        acts={"elder": [{"kind": "present", "f": "@fall", "len": 30}, {"kind": "headDrop", "f": "@told", "len": 24}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 73 FLASHBACK: a player once came down from the mountain with his cat.
    sb.add_shot("73", set_name=C, subject="pastplayer", shot="wide", azimuth=-14, azimuth_to=-8, fov=58, fov_to=54,
        card="Purpose=memory: player comes down from the mountain with his cat | Size=wide tracking | Continuity=pastplayer west from the gate, cat at his heel, villagers frozen",
        figs={
            "pastplayer": {"walk": {"via": [[19.2, 0.0, 3.0], [11.5, 0.0, 3.5]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
            "cat": {"walk": {"via": [[19.6, 0.0, 4.2], [12.2, 0.0, 4.3]], "frames": [6, 52]}, "facing": 90, "look": "cam"},
            "adult1": {"at": [6.5, 0.0, 2.4], "facing": -60, "look": "pastplayer"},
            "mum": {"at": [4.0, 0.0, 2.0], "facing": -70, "look": "pastplayer"},
        },
        acts={
            "adult1": [{"kind": "expr", "f": "@player", "expr": "shock"}],
            "mum": [{"kind": "expr", "f": "@player", "expr": "worried"}],
        },
        raw=FLASH,
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "pastplayer", "start": 0, "end": "end", "size": "wide", "azimuth": -14, "azimuthTo": -8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "pastplayer", "f": [6, "end"]}, {"id": "cat", "f": [6, "end"], "min": 0.05}], "open": False})

    # 74 FLASHBACK: all the creepers ran. Elder Hiss ran too.
    sb.add_shot("74", set_name=C, subject="elder", shot="wide", azimuth=14, azimuth_to=8, fov=58, fov_to=54,
        card="Purpose=memory: the whole village runs, Elder Hiss too | Size=wide tracking | Continuity=brother at the front, elder behind, player+cat advancing east",
        figs={
            "brother": {"walk": {"via": [[2.0, 0.0, 4.0], [-10.0, 0.0, 3.4]], "frames": [0, 46]}, "facing": 90, "look": "cam", "gait": "run"},
            "elder": {"walk": {"via": [[4.0, 0.0, 3.6], [-6.0, 0.0, 3.4]], "frames": [0, 52]}, "facing": 90, "look": "cam", "gait": "run"},
            "mum": {"walk": {"via": [[8.0, 0.0, 3.0], [-2.0, 0.0, 3.9]], "frames": [4, 54]}, "facing": 90, "look": "cam", "gait": "run"},
            "adult1": {"walk": {"via": [[10.0, 0.0, 2.6], [0.0, 0.0, 3.0]], "frames": [8, 56]}, "facing": 90, "look": "cam", "gait": "run"},
            "pastplayer": {"walk": {"via": [[11.5, 0.0, 3.5], [8.0, 0.0, 3.6]], "frames": [0, 52]}, "facing": 90, "look": "cam"},
            "cat": {"walk": {"via": [[12.2, 0.0, 4.3], [9.0, 0.0, 4.3]], "frames": [0, 50]}, "facing": 90, "look": "cam"},
        },
        acts={"elder": [{"kind": "panicJump", "f": "@ran", "n": 2, "every": 14, "hop": 0.24}]},
        raw={**FLASH, "tags": ["ignore:elder@0-2"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "elder", "start": 0, "end": "end", "size": "wide", "azimuth": 14, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [6, "end"]}], "open": False})

    # 75 FLASHBACK: his big brother was the first to run.
    sb.add_shot("75", set_name=C, subject="brother", shot="medium", azimuth=16, azimuth_to=10, fov=52, fov_to=48,
        card="Purpose=memory: big brother leads the run, first and fastest | Size=medium tracking | Continuity=brother ahead west, elder chasing",
        figs={
            "brother": {"walk": {"via": [[-10.0, 0.0, 3.4], [-18.0, 0.0, 3.0]], "frames": [0, 40]}, "facing": 90, "look": "cam", "gait": "run"},
            "elder": {"walk": {"via": [[-6.0, 0.0, 3.4], [-13.0, 0.0, 3.6]], "frames": [0, 42]}, "facing": 90, "look": "brother", "gait": "run"},
        },
        acts={"elder": [{"kind": "reach", "f": "@first", "target": [-17.0, 1.0, 3.0], "len": 34}]},
        raw=FLASH,
        cam_overrides={"shots": [{"shot": "medium", "move": "track", "subject": "two:brother,elder", "start": 0, "end": "end", "size": "medium", "sizeTo": "medium", "azimuth": 16, "azimuthTo": 10, "fov": 52, "fovTo": 48, "headroom": 0.24}]},
        compose={"see": [{"id": "brother", "f": [4, "end"]}, {"id": "elder", "f": [4, "end"]}], "open": False})

    # 76 FLASHBACK END: but he never came back (the grade fades back to the present).
    sb.add_shot("76", set_name=C, subject="elder", shot="medium", azimuth=10, azimuth_to=6,
        card="Purpose=memory's end: the brother walks into the dark and never returns | Size=medium | Continuity=elder west, reaching after the receding brother",
        figs={
            "elder": {"at": [-12.5, 0.0, 4.0], "facing": 90, "look": "brother"},
            "brother": {"walk": {"via": [[-16.5, 0.0, 2.8], [-19.4, 0.0, 2.4]], "frames": [0, 30]}, "facing": 90, "look": "cam"},
        },
        acts={"elder": [{"kind": "reach", "f": 0, "target": [-19.0, 1.0, 2.4], "len": 30},
                        {"kind": "headDrop", "f": "@never", "len": 30},
                        {"kind": "expr", "f": "@never", "expr": "sad"}]},
        raw={"flashback": [[0, 1.0], ["end-14", 1.0], ["end", 0.0]]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 77 That's why we hide from cats... and players.
    sb.add_shot("77", set_name=C, subject="two:elder,kid", shot="two_shot",
        card="Purpose=the law stated plainly | Size=held wide two-shot | Continuity=elder west pointing east at cat",
        figs={
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -80, "look": "kid"},
            "kid": {"at": [9.0, 0.0, 4.3], "facing": 80, "look": "elder"},
        },
        acts={"elder": [{"kind": "point", "f": "@cats", "target": [10.5, 0.5, 4.2], "len": 28}]},
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.5, 0.7, 3.9], "facing": 0, "h": 2.0, "min_d": 13.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 78 Nobody said anything. The whole village went quiet.
    sb.add_shot("78", set_name=C, subject="kid", shot="wide",
        card="Purpose=village quiet after the story | Size=held wide | Continuity=all still, cat sitting east",
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "elder"},
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -80, "look": "kid"},
            "mum": {"at": [4.0, 0.0, 4.0], "facing": -85, "look": "cam"},
            "adult1": {"at": [-8.0, 0.0, 3.8], "facing": -80, "look": "cam"},
        },
        acts={
            "kid": [{"kind": "headDrop", "f": "@quiet", "len": 36}],
            "elder": [{"kind": "headDrop", "f": "@quiet", "len": 30}],
            "mum": [{"kind": "expr", "f": "@quiet", "expr": "sad"}],
        },
        raw={"fxProps": CAT(10.5, 4.2, 0)},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.2, 0.7, 4.1], "facing": 0, "h": 2.0, "min_d": 13.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -8, "azimuthTo": 6, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 79 Scratching at the village gate.
    sb.add_shot("79", set_name=C, subject="kid", shot="wide", azimuth=-14, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=scratching at the gate, all turn | Size=wide | Continuity=cat turns east, kid stares east",
        acts={
            "kid": [{"kind": "expr", "f": "@scratching", "expr": "shock"}],
            "elder": [{"kind": "expr", "f": "@scratching", "expr": "worried"}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -90, "look": "cam"},
            "elder": {"at": [2.0, 0.0, 3.6], "facing": -85, "look": "kid"},
            "cat": {"at": [11.8, 0.0, 3.4], "facing": -90, "look": [20.0, 0.6, 4.0]},
        },
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -14, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 80 My cat turned toward the sound.
    sb.add_shot("80", set_name=C, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=cat turns east toward the gate sound | Size=medium | Continuity=kid watching cat orient east",
        figs={
            "kid": {"at": [9.0, 0.0, 4.3], "facing": -80, "look": "cam"},
            "cat": {"at": [11.8, 0.0, 3.4], "facing": -90, "look": [20.0, 0.6, 4.0]},
        },
        acts={"kid": [{"kind": "expr", "f": "@turned", "expr": "worried"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 81 She ran toward the gate before he could stop her.
    sb.add_shot("81", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=cat bolts east, kid chases | Size=wide tracking | Continuity=kid sprint east, cat racing for the gate",
        figs={
            "kid": {"walk": {"via": [[9.0, 0.0, 4.3], [16.0, 0.0, 4.2]], "frames": [0, 44]}, "facing": -90, "look": "cam", "gait": "run"},
            "cat": {"walk": {"via": [[11.8, 0.0, 3.4], [16.0, 0.0, 3.8], [19.4, 0.0, 4.0]], "frames": [0, 40]}, "facing": -90, "look": "cam", "gait": "run"},
        },
        acts={"kid": [{"kind": "reach", "f": "@stop", "target": [18.0, 0.8, 4.0], "len": 24}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 82 I chased after her.
    sb.add_shot("82", set_name=C, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=chasing her to the gate | Size=wide tracking | Continuity=kid east into the gate mouth",
        figs={"kid": {"walk": {"via": [[16.0, 0.0, 4.2], [19.0, 0.0, 4.1]], "frames": [0, 36]}, "facing": -90, "look": "cam", "gait": "run"}},
        acts={"kid": [{"kind": "expr", "f": "@chased", "expr": "worried"}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 83 HUGE player on top of the gate arch. (CUT to mouth)
    sb.add_shot("83", set_name=M, cut=True, subject="playerkid", shot="low_angle", azimuth=-20, azimuth_to=-14, fov=54, fov_to=50,
        card="Purpose=huge player silhouetted on the arch, cat at the gate below | Size=low-angle wide | Continuity=player on top of the arch, kid small below, cat looking up",
        figs={
            "playerkid": {"at": [7.5, 7.0, -5.0], "facing": 0, "look": "kid"},
            "kid": {"at": [8.8, 0.0, -1.6], "facing": 175, "look": [7.5, 8.2, -5.0]},
            "cat": {"at": [8.4, 0.0, -2.6], "facing": 180, "look": [7.5, 7.8, -5.0]},
        },
        acts={
            "playerkid": [{"kind": "expr", "f": 8, "expr": "neutral"}],
            "kid": [{"kind": "expr", "f": "@above", "expr": "shock"}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "low_angle", "move": "hold", "subject": {"at": [7.5, 0.0, -3.8], "facing": 0, "h": 10.5, "min_d": 13.0}, "azimuth": -12, "azimuthTo": 8, "elevation": -3, "elevationTo": -5, "fov": 58, "fovTo": 54, "headroom": 0.2}]},
        compose={"see": [{"id": "playerkid", "f": [6, "end"]}, {"id": "kid", "f": [6, "end"]}], "open": False})

    # 84 The other creepers followed to see. The player drops down among them.
    sb.add_shot("84", set_name=M, subject="kid", shot="wide",
        card="Purpose=creepers spill out of the arch, player leaps down | Size=held wide | Continuity=player lands centre, cat runs to him, crowd rings them",
        figs={
            "kid": {"at": [8.8, 0.0, -1.6], "facing": 168, "look": "playerkid"},
            "playerkid": {"keys": [
                {"at": [7.5, 7.0, -4.6], "f": 0, "facing": 0},
                {"at": [7.2, 7.0, -3.6], "f": 8, "facing": 0},
                {"at": [6.8, 0.0, 1.4], "f": 24, "facing": 5},
                {"at": [6.8, 0.0, 1.4], "f": "end", "facing": 5},
            ], "look": "cam"},
            "cat": {"walk": {"via": [[8.4, 0.0, -2.6], [8.3, 0.0, 0.6]], "frames": [10, 34]}, "facing": 0, "look": "playerkid"},
            "elder": {"walk": {"via": [[7.0, 0.0, -4.6], [6.6, 0.0, -1.8], [4.6, 0.0, 1.6]], "frames": [4, 44]}, "facing": -90, "look": "playerkid"},
            "mum": {"walk": {"via": [[8.4, 0.0, -4.6], [9.6, 0.0, 1.8]], "frames": [8, 48]}, "facing": -90, "look": "playerkid"},
            "adult1": {"walk": {"via": [[6.4, 0.0, -4.6], [6.8, 0.0, -2.0], [3.6, 0.0, 0.6]], "frames": [12, 52]}, "facing": -90, "look": "playerkid"},
        },
        acts={
            "playerkid": [{"kind": "land", "f": 24, "len": 14}],
            "elder": [{"kind": "expr", "f": 22, "expr": "shock"}],
            "cat": [{"kind": "sit", "f": 38}],
        },
        raw={"tags": ["airborne:playerkid@0-24"]},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.4, 0.7, 3.4], "facing": 0, "h": 2.2, "min_d": 12.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 62, "fovTo": 58, "headroom": 0.34}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "kid", "f": [6, "end"]}], "open": False})

    # 85 Then they saw him.
    sb.add_shot("85", set_name=M, subject="elder", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=elder sees the huge player | Size=medium reaction | Continuity=elder staring up-east at the player, cat at his feet",
        figs={
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 170, "look": "elder"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"elder": [{"kind": "expr", "f": "@saw", "expr": "shock"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [5.7, 0.7, 1.5], "facing": 0, "h": 2.2, "min_d": 7.0}, "azimuth": -12, "azimuthTo": 8, "fov": 48, "fovTo": 44}]},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 86 One player. One cat.
    sb.add_shot("86", set_name=M, subject="two:playerkid,cat", shot="two_shot",
        card="Purpose=one player, one cat tableau | Size=held wide | Continuity=player standing over the sitting cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": 6, "expr": "neutral"}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [7.6, 0.7, 1.2], "facing": 0, "h": 2.4, "min_d": 8.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 56, "fovTo": 52, "headroom": 0.3}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.05}], "open": False})

    # 87 Just like the First Fall.
    sb.add_shot("87", set_name=M, subject="elder", shot="dutch", azimuth=-16, azimuth_to=-12,
        card="Purpose=just like the First Fall (dread tilt) | Size=dutch medium | Continuity=elder frozen staring at the player",
        figs={"elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": [6.8, 1.2, 1.4]}},
        acts={"elder": [{"kind": "expr", "f": "@fall", "expr": "worried"}, {"kind": "headDrop", "f": "@fall", "len": 26}]},
        raw={},
        compose={"see": [{"id": "elder", "f": [4, "end"]}], "open": False})

    # 88 Everyone froze. Some started backing away.
    sb.add_shot("88", set_name=M, subject="kid", shot="wide",
        card="Purpose=freeze, backing away | Size=held wide | Continuity=creepers stepping back west, kid frozen centre, player and cat still",
        figs={
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -90, "look": "playerkid"},
            "mum": {"walk": {"via": [[4.4, 0.0, 3.2], [3.0, 0.0, 3.5]], "frames": [0, 36]}, "facing": -90, "look": "playerkid"},
            "adult1": {"walk": {"via": [[3.4, 0.0, 2.6], [1.8, 0.0, 2.9]], "frames": [0, 36]}, "facing": -90, "look": "playerkid"},
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 170, "look": "kid"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={
            "elder": [{"kind": "expr", "f": "@froze", "expr": "shock"}],
            "mum": [{"kind": "backWalk", "f": 0, "len": 30}],
            "adult1": [{"kind": "backWalk", "f": 2, "len": 30}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [4.8, 0.7, 3.8], "facing": 0, "h": 2.2, "min_d": 11.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 60, "fovTo": 56, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 89 I couldn't move either.
    sb.add_shot("89", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=couldn't move (frozen kid) | Size=face close-up | Continuity=solo kid look cam",
        figs={"kid": {"at": [6.2, 0.0, 3.8], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@move", "expr": "shock"}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 90 The player looked at all of us.
    sb.add_shot("90", set_name=M, subject="playerkid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=player looks over the crowd | Size=medium | Continuity=player slow head sweep over the frozen creepers",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 0, "look": "kid"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "headShake", "f": "@looked", "len": 24}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [6.6, 0.7, 2.4], "facing": 0, "h": 2.3, "min_d": 9.0}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 91 Then he looked down at the cat.
    sb.add_shot("91", set_name=M, subject="playerkid", shot="three_quarter", azimuth=-14, azimuth_to=-10,
        card="Purpose=looks down at the cat | Size=medium | Continuity=player head drops to the cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "headDrop", "f": "@down", "len": 26}], "cat": [{"kind": "sit", "f": 0}]},
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.5, 0.7, 1.0], "facing": 0, "h": 2.4, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "cat", "f": [4, "end"], "min": 0.04}], "open": False})

    # 92 He carefully picked her up.
    sb.add_shot("92", set_name=M, subject="playerkid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=carefully picking her up (kneel + reach) | Size=medium | Continuity=player kneels to the cat at his feet",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": -115, "look": "cat"},
            "cat": {"at": [8.3, 0.0, 0.6], "facing": 0, "look": "playerkid"},
        },
        acts={
            "playerkid": [{"kind": "kneel", "f": 8, "len": 44}, {"kind": "reach", "f": "@picked", "target": [8.3, 0.3, 0.6], "len": 28}],
            "cat": [{"kind": "sit", "f": 0}],
        },
        raw={},
        cam_overrides={"shots": [{"shot": "medium", "move": "hold", "subject": {"at": [7.5, 0.7, 1.0], "facing": 0, "h": 2.4, "min_d": 7.5}, "azimuth": -12, "azimuthTo": 8, "fov": 52, "fovTo": 48}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}], "open": False})

    # 93 She didn't struggle. She just stayed with him. (cat now held fx sprite)
    sb.add_shot("93", set_name=M, subject="two:playerkid,kid", shot="two_shot",
        card="Purpose=cat stays with him, held | Size=held wide two-shot | Continuity=player standing holding cat, kid watching",
        figs={
            "playerkid": {"at": [6.8, 0.0, 1.4], "facing": 0, "look": "kid"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": 168, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": "@struggle", "expr": "happy"}]},
        raw={"held": {"playerkid": [{"f": 0, "item": "fx:cat"}]}},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [6.6, 0.7, 2.4], "facing": 0, "h": 2.3, "min_d": 9.0}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 55, "fovTo": 51, "headroom": 0.3}]},
        compose={"see": [{"id": "playerkid", "f": [4, "end"]}, {"id": "kid", "f": [4, "end"]}], "open": False})

    # 94 He turned and walked away, carrying her.
    sb.add_shot("94", set_name=M, subject="playerkid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=player walks away carrying her | Size=wide tracking | Continuity=player east along the ledge, kid watching",
        figs={
            "playerkid": {"walk": {"via": [[6.8, 0.0, 1.4], [12.6, 0.0, 1.0]], "frames": [0, 48]}, "facing": -90, "look": "cam"},
            "kid": {"at": [6.2, 0.0, 3.8], "facing": -80, "look": "playerkid"},
        },
        acts={"playerkid": [{"kind": "expr", "f": 10, "expr": "neutral"}]},
        raw={"held": {"playerkid": [{"f": 0, "item": "fx:cat"}]}},
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "playerkid", "start": 0, "end": "end", "size": "wide", "azimuth": -16, "azimuthTo": -10, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "playerkid", "f": [6, "end"]}], "open": False})

    # 95 Watched until he disappeared. Sigh of relief.
    sb.add_shot("95", set_name=M, subject="kid", shot="wide",
        card="Purpose=watching him go, sigh of relief | Size=held wide | Continuity=player exits east, creepers sag with relief",
        figs={
            "kid": {"at": [6.2, 0.0, 3.8], "facing": -80, "look": "playerkid"},
            "playerkid": {"keys": [
                {"at": [12.6, 0.0, 1.0], "f": 0},
                {"at": [13.6, 0.0, 1.0], "f": 26},
                {"at": [13.6, 0.0, 1.0], "f": 30, "hidden": True},
            ], "facing": -90, "look": "cam"},
            "elder": {"at": [4.6, 0.0, 1.6], "facing": -80, "look": "playerkid"},
            "mum": {"at": [4.4, 0.0, 3.2], "facing": -80, "look": "playerkid"},
        },
        acts={
            "kid": [{"kind": "expr", "f": "@relief", "expr": "happy"}],
            "elder": [{"kind": "headDrop", "f": "@sigh", "len": 28}],
            "mum": [{"kind": "headDrop", "f": "@sigh", "len": 24}],
        },
        raw={"held": {"playerkid": [{"f": 0, "item": "fx:cat"}]}},
        cam_overrides={"shots": [{"shot": "wide", "move": "hold", "subject": {"at": [5.6, 0.7, 3.8], "facing": 0, "h": 2.2, "min_d": 10.5}, "start": 0, "end": "end", "size": "wide", "azimuth": -12, "azimuthTo": 8, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})

    # 96 For the first time I conquered my fear. Proud.
    sb.add_shot("96", set_name=M, subject="kid", shot="medium", azimuth=-14, azimuth_to=-10,
        card="Purpose=conquered my fear, proud | Size=medium | Continuity=kid at the arch, fish bowl waiting by the dark opening behind him",
        figs={"kid": {"at": [7.1, 0.0, 2.2], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@proud", "expr": "happy_tears"}, {"kind": "bounce", "f": "@conquered", "n": 2, "every": 13, "hop": 0.2}]},
        props=[{"id": "fishbowl", "item": "bowl", "at": [7.6, 0.0, -2.8], "facing": 0}],
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 97 I wonder if everything we were taught was wrong.
    sb.add_shot("97", set_name=M, subject="kid", shot="face_closeup",
        card="Purpose=wondering if the teachings were wrong | Size=face close-up | Continuity=solo kid look cam, arch dark behind",
        figs={"kid": {"at": [7.1, 0.0, 2.2], "facing": 0, "look": "cam"}},
        acts={"kid": [{"kind": "expr", "f": "@wrong", "expr": "worried"}, {"kind": "headDrop", "f": "@wonder", "len": 28}]},
        compose={"see": [{"id": "kid", "f": [4, "end"]}], "open": False})

    # 98 Fish by the gate just in case; the parting look back, then north into the dark. Fade.
    sb.add_shot("98", set_name=M, subject="kid", shot="wide", azimuth=-16, azimuth_to=-10, fov=58, fov_to=54,
        card="Purpose=leaves a fish by the gate, looks back, walks north into the dark | Size=wide tracking | Continuity=fish onto the bowl, kid enters the arch with a last look at us",
        figs={"kid": {"walk": {"via": [[7.1, 0.0, 2.2], [7.6, 0.0, -4.6]], "frames": [0, 62]}, "facing": 180, "look": "cam"}},
        acts={
            "kid": [{"kind": "reach", "f": "@gate", "target": [7.6, 0.4, -2.8], "len": 26},
                    {"kind": "expr", "f": "@back", "expr": "happy_tears"}],
        },
        props=[{"id": "fishbowl", "item": "bowl", "at": [7.6, 0.0, -2.8], "facing": 0},
               {"id": "fishhand", "item": "cod", "heldBy": "kid"}],
        raw={
            "held": {"kid": [{"f": 0, "item": "fishhand"}, {"f": "@gate", "item": None}]},
            "items": [{"item": "cod", "from": [7.6, 0.8, -2.2], "land": [7.6, 0.14, -2.8], "f": "@gate", "dur": 8}],
            "fadeBlack": [[0, 0.0], ["end-24", 0.0], ["end", 1.0]],
        },
        cam_overrides={"shots": [{"shot": "wide", "move": "track", "subject": "kid", "start": 0, "end": "end", "size": "wide", "azimuth": 168, "azimuthTo": 172, "fov": 58, "fovTo": 54, "headroom": 0.34}]},
        compose={"see": [{"id": "kid", "f": [6, "end"]}], "open": False})


    sb.write(proj_dir)


if __name__ == "__main__":
    build_autokey(PROJ)
