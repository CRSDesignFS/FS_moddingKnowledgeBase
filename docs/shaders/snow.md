# Keep snow off interior walls

**Verified** · FS25 Building Shader, indoor wall faces. [Original finding UV-001](../../Knowledge/Standards.md#uv-001-fs25-building-shader-indoor-snow)

## Identify the channel first

Select an indoor wall face and inspect its UV layers. Identify UV1 by its role in the material. Layer names vary between assets. Save a before view of the UV2 building mask and one exterior face for comparison.

## Move only the interior islands

1. On UV1, select the complete islands belonging to the indoor faces. Check for shared exterior faces before moving.
2. In the UV Editor, press **G**, then **X**. Move left until the rightmost selected coordinate is below U = 0. For an island spanning U = 0.2 to 0.8, a shift of −1 gives −0.8 to −0.2.
3. Compare the vertical coordinates with the original. V should be unchanged. Confirm the UV2 mask still matches the before view.

## Check in winter

Compare an interior wall and its corresponding exterior from the same position before and after the change. The interior should stay clear while exterior snow remains possible.

**Rejected for this fix** · Moving down into negative V or moving UV2. If dirt remains indoors, investigate the dirt mask separately.
