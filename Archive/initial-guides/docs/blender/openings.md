# Fit a wall opening to an existing door

**Verified in a Blender prototype** · Static door on a non-enterable house.

Keep the door at its original dimensions. If a door looks too narrow, check the opening against the outside of the frame before scaling anything. Measuring the moving leaf alone leaves no room for the jambs.

## Fit the frame

1. Append a finished door assembly into a working collection. Keep the frame, leaf and fittings together. Check for shared mesh data before editing.
2. Align the bottom of the frame with the intended threshold. In front view, mark the outer edges of both jambs and the top of the frame.
3. Cut the wall to those marks. In side view, check how far the frame sits inside the reveal.
4. Inspect both sides in solid view. Look for wall faces crossing the leaf, daylight at the corners and a threshold floating above the floor.

## What changes for a working door?

A static prototype only establishes the fit. For a moving leaf, check the hinge pivot through the full swing, then verify the trigger, collisions and XML references separately in GIANTS Editor and in game.

Continue with [LOD and collision checks](lod.md).
