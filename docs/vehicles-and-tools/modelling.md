# Modelling

## Hose clips and distributor outlets

Check opposing rim vertices for alignment and constant spacing before inspecting normals. A twisted side can split into two visibly different triangles even when each triangle has correct normals. Check the evaluated mesh from both sides and rebake changed faces.

Check every clip on both wings for each selectable hose layout. Retain the lower section of a support only where it carries hoses. Use a simple solid retainer for grouped hoses and omit loose ties on single drops. Close unused distributor rims with an outward-facing face using the socket material. Check the active outlets separately for seating.

Mark non-bevelled hard edges sharp and as UV seams. Use 180° smoothing and a Weighted Normal modifier with Keep Sharp enabled and weight 100. Include original clips when checking edited assemblies. Inspect evaluated corner normals on flat faces, especially across triangulated ends. Check the finish under grazing light.

Follow the [Blender edge placement checks](../general-tooling-and-setup/blender/setup-and-preferences.md#decide-where-light-should-break-before-cutting-uvs). Test continuity across bevel shoulders as well as flatness on broad faces. Requiring every corner normal to match its own face incorrectly rewards faceting. Review isolated components because a hose assembly can hide a fully split clip in aggregate counts.

Keep clip detail UVs clear of corrugated hose normals. Bake affected mask islands after geometry and shading are final, isolating mutually exclusive configurations to prevent false shadows. Check the packaged masks and inspect both configurations in game.
