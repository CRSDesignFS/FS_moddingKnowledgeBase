# UV Mapping

## Packing a smaller normal map

Keep the most visible curved face continuous. Split long strips and less visible rear surfaces where this helps the islands fit. Set UVPackmaster's pixel margin for the actual target resolution and check for overlaps. Compare coverage and texel density on visible faces. Higher coverage alone does not guarantee equal detail at a smaller resolution. Rebake after packing and compare both silhouettes and reflections under identical lighting from front and oblique views.

## Consistent hose rib spacing

Identify the repeating hose texture coordinate and the mask UVs from their material connections. Calculate the centre of each cross-section in the working pose. Accumulate the distance between consecutive centres along the hose.

Use an approved hose to measure texture repeats per metre. Set the longitudinal coordinate of each ring to its starting value plus the signed cumulative distance multiplied by that rate. Preserve the winding direction, circumferential coordinate and separate mask layout.

Compare straight runs, tight bends and the last rings at both fittings. Check the folded position as well. Copied UVs can compress the ribs on one line and stretch them on another. Inspect newly duplicated brackets and ties for overlapping mask islands before baking.
