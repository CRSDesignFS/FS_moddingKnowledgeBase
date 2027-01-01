# vMask

## Repeated rotating parts

Check which hub and axle faces remain visible across selectable rims. Reserve mask space against all users of the atlas, including the other configuration. Bake one representative part in isolation when repeats share the same UV layout. Verify that simplified versions still land on the intended areas. Check wear around the full rotation and inspect the painted centre separately.

## Avoid shadows from moving or optional equipment

A dark outline that stays on a panel when the part moves can be baked into the ambient occlusion (AO). Compare the panel with the part fitted, removed and folded. Inspect the mask channel on the receiving faces with lighting disabled. Check the exported material and texture path as well as Blender's preview.

1. Save the current render visibility and work in a copy. Disable rendering for every decal, including bolt decals and objects identified by their decal material. Viewport hiding alone can leave a decal in the bake.
2. For each receiving surface, include the pieces that stay fixed relative to it. Exclude removable options and parts that move away. For a hopper, leave out the optional GPS dome and folding rail. Keep the fixed walkway and welded fittings.
3. Bake a removable part separately when it needs its own shading. Keep self-occlusion within a rigid assembly. Check that moving parts still render and cast appropriate live shadows after restoring visibility.
4. Check the actual shader and UV inputs. In the tested vehicle mask, red controls wear, green carries AO and blue controls dirt. For an isolated defect, correct only the affected AO region and regenerate its mip levels. Compare the decoded DDS because block compression can affect neighbouring colours.
5. Inspect the clean machine with the option off, then fitted, and throughout the animation. Look for a remaining outline, a bright patch or lost contact shading. Check every model sharing that image. A packed Blender copy may need a separate refresh.

## Wear and dirt on rotating parts

Map wear by contact radius. A rotating wheel presents its entire circumference to the soil. Keep the hub painted and favour the smooth rim or the crowns of the star teeth. Check which end of each UV strip represents the outer edge. A stripe centred on the UV island can put wear in the wrong place.

Compare maximum wear with dirt disabled, then test dirt separately. Check texel density on steel and rubber before increasing texture resolution. Retain an approved dirt pattern when adjusting wear. See [UV Mapping](uv-mapping.md) and [Testing](testing.md).
