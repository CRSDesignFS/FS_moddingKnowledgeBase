# Stop road markings disappearing in Blender

**Verified** · Blender 5.1 viewport, separate alpha-textured markings over an alpha-textured road. [Original finding MAT-001](../../Knowledge/Standards.md#mat-001-blender-51-viewport-decals)

1. Orbit until a white line disappears. Save the view so you can repeat the test.
2. Select the marking mesh and identify its material. If other objects share it, work on an independent copy for the test.
3. In Material Properties, open the surface settings and set **Render Method** to **Dithered**.
4. Orbit through the same angle with the road visible. Check another marking that uses the same material.

Changing the camera clipping range did not solve this case. If a marking still flickers, inspect the gap between the surfaces in side view before changing more settings.

**Untested** · This result does not establish Cycles, GIANTS Editor or in-game behaviour.
