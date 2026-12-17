# Check a wall segment at both LODs

**Project example** · A 2 m wall module used 971 triangles at LOD0 and 108 at LOD1. Ten repeats made one 20 m segment. These figures describe one asset, not a target budget.

## Compare the same section twice

1. Place two neighbouring segments on a curve so a join is visible. Keep the camera fixed.
2. Show LOD0 alone. Check the top edge, base and both ends. Repeat with LOD1 alone.
3. If the ends shift, compare the child transforms and origins against their common parent before adjusting the geometry.
4. Show collision geometry as wire. Check for a gap at the join and any collision extending into a gate opening.

## Test after export

In GIANTS Editor, move towards and away from the join. Record the viewing distance if a seam opens during the switch. In game, walk along both sides and through the gate. Record collision results separately from the visual transition.

A fence that faces the wrong way needs a different check. See [reverse fence facing](../scripting/fences.md).
