# Setup and Preferences

## Baking high-poly detail onto a lower-poly mesh

Use this workflow for complex parts where fine surface detail costs substantial geometry, especially when a part repeats many times. A tangent-space normal map changes how light reflects. Keep geometry wherever the outline, clearance, contact surface or cast shadow matters.

1. Preserve the approved high-poly source. Build a separate target at the same scale, orientation and origin. Check both meshes for reversed faces and folded triangles, especially where the number of vertices changes between rings.
2. Finalise the target's smoothing, sharp edges, seams and weighted normals using the defaults below. Unwrap the target with padding between islands. Keep its triangulation and tangent basis consistent through export.
3. In Cycles, create a **Non-Color** target image and select its Image Texture node in every target material. Select the source first and make the target active. Bake **Normal** in **Tangent** space with **Selected to Active** enabled.
4. Adjust the cage and ray distance to reach the source without hitting adjacent surfaces. If bolts, washers or overlapping shells interfere, move each matching source and target pair together for the bake, then restore their positions. Save or pack the image.
5. Connect the image through a **Normal Map** node to the shader's Normal input. Compare source and target with the same material, camera and lighting. Check grazing highlights, the outline, seams and recesses. Dark patches warrant checks of winding, missed rays, overlapping UVs and the target's tangent basis.
6. Count triangles and exported vertices across all copies. Hard edges and UV seams can split vertices. Check the destination shader's normal convention and verify in the editor and in game. Rebake if the target topology, UVs or normals change.

Keep wear, dirt and ambient occlusion in the appropriate separate masks. A successful normal bake does not validate them.

## Shading defaults for Blender models

Apply these defaults to new geometry across all Blender modelling projects, including buildings, props and vehicles.

1. Mark non-bevelled hard edges both **Sharp** and **Seam**. Leave the transitions across an intentional bevel smooth. Keep the subdivisions of curved surfaces continuous.
2. Smooth the faces with **Auto Smooth at 180°**. In Blender versions using sharp edges directly, smooth the faces and retain the explicit sharp edges. Avoid adding automatic angle splits below 180°.
3. Add **Weighted Normal** with **Keep Sharp** enabled and **Weight 100**. On meshes shared with finished geometry, limit the modifier to the edited area so existing custom normals stay intact.

The aim is to keep broad faces flat under moving light while preserving clean edge transitions and predictable UV cuts. Check sharp and seam overlays, inspect highlights at a grazing angle and repeat the check after export. A repeating texture pattern on a flat face also warrants a check of the normal map and UVs. Changing the vertex normals alone cannot remove detail sampled from a texture.

### Decide where light should break before cutting UVs

1. Inspect the untextured mesh under a moving highlight. Keep intentional creases sharp. Keep both shoulders of a physical bevel, its intermediate segments and flat triangulation diagonals smooth wherever the surface should read as continuous. A fully chamfered part can have no sharp edges. Avoid a universal angle threshold.
2. Choose cuts for each UV map. In this tangent-space workflow, split and pad the normal-map UVs at hard normal breaks. Add seam-only cuts for flattening or distortion. For example, open a smooth cylinder along one hidden longitudinal edge and keep shading continuous there. For a strap, try a continuous perimeter strip with one hidden opening and separate caps. Keep the bevel attached to a neighbour where stretch permits. Compare checker distortion and texel density before packing.
3. Verify actual UV coordinates. Clearing seam flags leaves an existing unwrap intact. Scripted per-face projection can still disconnect every face. Inspect each channel separately and preserve shader tile offsets. Check padding at reduced mip levels.
4. Check evaluated corner normals across bevel boundaries and over the broad planes. Keep Sharp preserves every marked split, including accidental ones. Compare Face Area and Angle weighting on a duplicate if broad faces bow. Review custom normals and modifier order. Preserve unrelated authored normals.
5. Compare untextured shading, a neutral tangent normal and the baked map under identical lighting. The Cycles Bevel node changes shading only. Check its radius against model scale, existing bevel width and nearby edges. Rebuild tangent normals after changing target smoothing, UVs or triangulation. Verify the exported tangents, normal convention and in-engine appearance before approval.

Review any bevelled component with every edge marked sharp, or an island per face. Use the read-only Scripts/audit_blender_edges.py on selected meshes as a first pass. It counts source flags and UV discontinuities. Inspect the evaluated mesh separately. An intentionally faceted object may legitimately have all hard edges.

See Blender's [seam guidance](https://docs.blender.org/manual/en/4.4/modeling/meshes/uv/unwrapping/seams.html), [Weighted Normal settings](https://docs.blender.org/manual/en/3.0/modeling/modifiers/modify/weighted_normal.html) and [Cycles Bevel node](https://docs.blender.org/manual/en/latest/render/shader_nodes/input/bevel.html).
