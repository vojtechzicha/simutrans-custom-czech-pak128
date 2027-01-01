# What is left of the old rail renderer

**Don't make trains with this.** Every train except the cars of the Petřín funicular is a 3D model from `tools/blendrender/`
(`CLAUDE.md`, "Trains: the new style"). The model scripts of the old trains were deleted on 1 January 2027; they are in the git history.

- `render.py`, `railkit.py`, `style.py`: the box raycaster, its calibration and the rules of the old look. The tram tools in
  `tools/tramrender/` read them.
- `dpp_funicular.py`: the funicular cars.
