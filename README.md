# GPT2

## Image-based 3D reconstruction

`assets/white_scout_mech.obj` is an editable, material-assigned OBJ reconstruction of the white articulated scouting mech in the supplied reference image. It prioritizes readable silhouette and recognizable mechanisms: a low armored fuselage, cockpit hump, exposed circular joints, forward blade arms, paired rear blade legs, and small red warning accents.

- Axis convention: **X** length (nose at negative X), **Y** up, **Z** width.
- Materials: `white_paint`, `dark_mechanics`, `black_rubber`, and `red_accent`, in `assets/white_scout_mech.mtl`.
- Regenerate deterministically with `python scripts/build_mech_spider_obj.py`.

The reference shows one illustrative view only, so occluded/back-side geometry is a symmetrical engineering reconstruction rather than a measured scan.
