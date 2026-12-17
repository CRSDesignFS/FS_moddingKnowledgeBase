# Confirmed modelling rules

## UV-001 | FS25 Building Shader indoor snow

Chris confirmed that shifting the indoor UV1 islands into negative U stopped snow appearing on interior walls. Preserve V and leave UV2 building mask coordinates unchanged. Identify the channel by its role before editing since Blender layer names vary.

Rejected for this fix — moving islands into negative V or editing the mask UVs. Snow exclusion does not guarantee a clean dirt mask.

Check the affected faces in the UV editor, compare UV2 before and after, then check interior and exterior surfaces in winter.

## MAT-001 | Blender 5.1 viewport decals

For separate alpha road markings over an alpha road, Render Method set to Dithered resolved disappearance while orbiting. Changing clip distances failed in this case. Orbit the same view to verify. Cycles behaviour remains unverified.

## FENCE-001 | Post and rail

Chris confirmed postAndRailFence_to_20m_chunk_V5.py. Use REVERSE_FENCE_FACING=True to flip facing while preserving the first post at the gate and spacing along the curve. Check collision alignment after reversing. This applies to the V5 post and rail tool only.
