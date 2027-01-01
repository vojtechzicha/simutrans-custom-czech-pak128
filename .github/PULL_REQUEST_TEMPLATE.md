## Summary
<!-- What family / livery / build change does this PR introduce? -->

## Type of change
- [ ] New family
- [ ] New livery on an existing family
- [ ] Tweak to existing data (cost, speed, dates, constraints, …)
- [ ] Sprite fix / repaint
- [ ] Build script / tooling
- [ ] Docs / repo hygiene

## Checklist
- [ ] No generated files committed (`build/`, `dist/`, `*.pak` are gitignored)
- [ ] `python build.py <family> --no-install` runs cleanly
- [ ] Generated sheets were regenerated from their `tools/` script, not edited by hand
- [ ] A new or changed train is a 3D model from `tools/blendrender/`, with its `@2x` sheets
- [ ] PNG transparency uses RGB `(231, 255, 255)`; no unreferenced columns/rows
- [ ] `family.copyright` names the upstream source (build appends `vojtechzicha`)
- [ ] Verified in-game (depot + at least one direction of travel)

## Screenshots (for sprite changes)
