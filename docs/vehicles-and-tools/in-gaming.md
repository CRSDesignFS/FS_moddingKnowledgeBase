# In-Gaming

## Store icons with configured wheels

In GIANTS Icon Generator 10.0.5, point the mods directory at a folder containing the unpacked mod with modDesc.xml at its root. A ZIP alone produced zero listed mods in testing. Clear Standalone I3Ds and select the vehicle XML in Store Items so the generator loads configured wheels. Check the final transparent 512 × 512 image for visible tyres, rims and any folded wing wheels before packaging the DDS.

## Bringing a new working width into FS25

1. Keep the approved source and installed ZIP backed up. Prepare the new model as a separate export target. Confirm width, row count, working limits, wheel pivots and collision geometry.
2. In the Community Exporter, check physics, merge groups, Merge Children, skin bindings, external references, renderability, CPU mesh, clip distances, shadows, decal layers, lighting and user attributes against the reference I3D. Ensure each rotating row part remains independently addressable.
3. Switch between debug and export materials. Compare colour scales, shader variations and mask paths. Preserve valid `$data/` paths. Keep modified masks and rotation tables local to the intended model. Check the converted I3D and shapes together.
4. Resolve XML mappings against the new hierarchy. Check component joints, wheel physics, folding, work areas, AI markers, store options and rotation tables. Register the vehicle in `modDesc.xml`. Verify the model identifier and branding in the shop.
5. Run the [test checklist](testing.md) on the exact staged files. Compare the ZIP contents with the working folder and keep the previous release available until the game checks pass.
