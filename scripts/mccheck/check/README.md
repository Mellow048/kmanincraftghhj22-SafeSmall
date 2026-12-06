# Staging Gate (`gate.py`) Quick Reference

Checks every camera frame and actor path in `public/mc-preview/<slug>/short/direction.json` against the voxel collision grid.

```bash
python3 scripts/mccheck/gate.py --base public/mc-preview/<slug>/short
python3 scripts/mccheck/gate.py --base mc-preview/<slug>/short --shots 04,05 -v
python3 scripts/mccheck/check/probe.py public/mc-preview/<slug>/main x y z
```

## Rules

| Code | Severity | Meaning & Fix |
|---|---|---|
| `CAM_SOLID` / `WALL` | FAIL | Camera in/near wall. Move buildings `z <= 3` and keep camera on open `+Z` (`z >= 8`). |
| `BLOCKED` | FAIL (lead) | Solid block between lens and lead's head/chest. Remove overhang or add `occluded:<id>@a-b`. |
| `FLOAT` / `SUNK` | FAIL | Feet off ground `> 0.15m`. Check ground `y=-1` or add `airborne:<id>@a-b` during falls/jumps. |
| `CLIP` | FAIL | Actor body overlaps a solid block. Shift `[x,y,z]` 0.5m away from walls/furniture. |
| `FACING` | FAIL | Walking while facing away (`> 60 deg`). Add `backstep:<id>@a-b` if intentional. |
| `HEAD_CUT` / `BEHIND` | FAIL | Head clipped by frame edge or behind lens. Add `exit:<id>@0-12` on arrival/exit pans. |
| `OUT_OF_SET` | FAIL | Actor/camera outside set bounds. Expand `Stage.set_ground(...)`. |

**Tag syntax** in `raw.tags`: `block_ecu`, `wide`, `airborne[:id][@a-b]`, `backstep[:id][@a-b]`, `exit[:id][@a-b]`, `occluded[:id][@a-b]`, `ignore[:id][@a-b]`, `lead:<id>`.
Facing convention: `0` = `+z` (toward camera), `-90` = `+x`, `90` = `-x`, `180` = `-z`.
