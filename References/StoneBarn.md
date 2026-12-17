# Stone barn exercise | 17 December 2026

Two Stephen Dorey reference views, Getty 506609907 and 506609889. Target the foreground barn with the steep main ridge, left lean-to, loft shutter and projecting cross-gable over a recessed double entrance. Rear elevation and exact dimensions unknown.

## Observations from Blender 5.1.0

Scene unit scale 1.0. Existing roots stoneBarnComplex01, stoneBarnComplex02 and stoneBarnOpenFront01 had unit scale. Use 02:stoneBarnComplex02 for comparison.

- Walls use oldStoneWall03_stoneBarnComplex02. Roof uses slateRoofOld01_stoneBarnComplex02_mat. Both have UVMap and UVMap.001. Complex01 walls use UVMap and UV2. Verify channel roles and actual UV density per material.
- Roof and main collision object have static rigid bodies, group 103c and mask fffffbff. Visual walls have no rigid body. These values are observations for those objects only.
- Compare vis, animated, winter, deco, collision, lights, clearAreas, levelAreas, indoorAreas, testAreas and tipOcclusionUpdateAreas against the intended placeable.

## Provisional build

DEV_stoneBarnComplex03, root 04:stoneBarnComplex03 offset 32 m along X for review. Created in a live session. Persistence to disk unverified. The new wall, roof, beam and collision meshes passed Blender mesh validation. Doors reuse source data. Check data users before edits.

Review geometry first. Check roof valleys and end caps, door clearance, visible gaps, internal faces and collision coverage. Replace provisional per-face UV packing and automatic interior guesses with reviewed mapping. Check snow, masks, seasonal meshes, placeable areas, animation bindings, export and gameplay separately. No production approval yet.

## Feedback log

For each correction record the selected object, observed issue, desired construction, reason, scope and acceptance test. Promote general rules to Standards.md when confirmed.
