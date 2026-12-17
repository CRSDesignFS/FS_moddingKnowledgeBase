# Reverse a fence without moving its first post

**Verified** · Blender post-and-rail tool V5. [Original finding FENCE-001](../../Knowledge/Standards.md#fence-001-post-and-rail)

Use this when the first post already sits against a gate but the rails face the wrong side. Reversing the curve also changes which end the generator starts from.

## Run a comparison

1. In a test copy, mark the first post location and record the gap to the gate. Keep the original curve direction and spacing.
2. In `postAndRailFence_to_20m_chunk_V5.py`, set the existing option to `REVERSE_FENCE_FACING=True`.
3. Generate a separate result with the same curve and compare it with the original. Check the first post, the last post and a bend.
4. Show the collision mesh in wire view. It should follow the reversed assembly without blocking the gate.

This page describes the V5 setting for people who already have the tool. The script is not distributed here. Wire and estate fences use different construction methods.
