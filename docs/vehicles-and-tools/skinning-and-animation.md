# Skinning and Animation

## Hose routing and folding

Use the [drill layout](seed-drills.md) to identify the complete path. Check **attachment, clearance and shape** separately. A wire can stay attached while piercing a hose. A hose can clear everything while folding back on itself.

### 1. Establish the motion

Use one set of rigid pivots. Overlay the working and transport references at the mounts before borrowing a pose. Record the source of wing, tower, wheel arm and ram motion. Mark borrowed animation and approximate XML timing as simulations.

For each pose, evaluate the deformed mesh after updating the scene. Transform the centres of hose rings into the current wing's local space using the inverse wing world matrix. Compare the same rings on the reference and candidate, especially just above and below the lower tie. World-space views can hide a kink behind the rotation of the whole wing. Check against the tank and opposite wing in a common space.

### 2. Route the static assembly

Seat the socket ends first. Separate overlapping shoulder runs in the working position. Keep their order through the support and give them a short parallel section before the fan towards the rows. Size each clip from the outside surfaces of the crossing tubes in its own plane. Check both ends of the clip and whether hoses actually run below the support plate. Confirm the black retainer touches its bracket as well as the bundle. A lower free tie may travel with the hoses.

### 3. Distribute the movement

Follow the rigid fittings at each end. Inspect actual vertex group influence on successive rings, the tie and the adjacent guide. Compare the equivalent section on a working rig. When a tower approaches the wing the inboard rise needs room to bow. Spread the change of influence along that rise so the tie travels with the bundle. If lines cross below a tie, preserve their order through it and test shifting the transition farther down. Recheck the first bend at the socket after each adjustment.

Keep the spring eye engaged and the free wire below the hoses where routed that way. Inspect the first cable rings and the change from spring to guide influence. If an intermediate point curls into a loop as its anchors approach, inspect its trajectory relative to the line between them. Simplify the free span and retest both ends before adding another control point.

### 4. Diagnose failures during playback

| Observation | Inspect first | Evidence to keep |
| --- | --- | --- |
| Eye drifts away | Local eye position and weights at the fixed end | Eye relative to its ring at each pose |
| Hose doubles back despite clear wire | Tie influence and the bend on either side | Matched wing-local views through the transition |
| Wire only hits near transport | Outer support-to-spring span as well as the inner one | First and last contact frame and affected pair |
| Clip hangs clear of its base | Separate tests against the hose and support | Side view of the underside |
| Smoothed hydraulic pair hits the upright | Ring spacing, return offset and ram travel | Clearance after smoothing, including the return stroke |

Screen with sampled poses, then check every available frame in both directions. Test each wire against all same-wing hoses, adjacent hoses against each other and the assembly against frame, stops, tyres and tank. Record deliberate contact exclusions. Review continuous playback at normal speed and slowly near the tightest bend. Repeat on the exported vehicle in game. A sampled pass establishes only the tested poses and pairs.

## Flexible hoses and retaining clips

Start with the rigid pivots and fittings in the working position. Leave enough hose between couplings for a smooth bend. Check that the first rings leave each coupling along its axis. Twisting a rigid elbow to accommodate a short hose can move the kink to the next flexible section.

Route each line from a distinct outlet to its intended row. Inspect the upper guides and the smaller ties where the bundle splits. A hose can clear the metal while running outside the clip.

For a closed tie, project its opening onto a local plane. Find where each intended hose centreline crosses the plane and check that the crossing lies inside the loop. Separately test the hose surface against the tie, adjacent lines, frame and hopper. Inspect the result from several angles. A centreline check alone cannot establish clearance.

## Tension springs

Thread the spring eye through the fixed ring in the rest pose. Give the eye, cap and adjacent coil end the same rigid motion as the ring. Allow the cable end to move with the bundle. Blending the fixed end between two moving assemblies can pull the eye free. Locking it in the wrong place preserves a gap.

Track the eye in the ring's local coordinates through every frame. Check spring length, wire slope, attachment at both ends and clearance during the last few frames of folding. Repeat on both wings and in every distributor configuration. Verify the exported animation in game.

## Moving a rigged hose with a wing

For a genuinely hollow strap, inspect the actual triangles for accidental faces spanning its opening. Preserve the top and legs when opening the passage. For a solid visual retainer use the contact rules below.

Record the evaluated hose endpoints in world space before moving the mounts. After moving the rig, update the scene and measure the endpoints again at the same frame. Applying the entire mount displacement to the mesh can move weighted vertices twice. Correct only the remaining difference in the mesh's local deformation space. Check each endpoint against its fitting in the working pose and through the fold.

For bundled seed hoses, check each distributor option independently. Count distinct hoses through each lower tie and remove empty bands or redundant single-hose ties. Keep the hoses parallel through the band before spreading to the coulters. If adjacent tubes cross during folding, test moving the skin-weight transition below the band and check the whole cycle again. Verify the band follows the bundle in game.

Some implements use solid visual retainers with hoses passing through their faces. Exclude only the intended hose-to-retainer contact from interference checks. Test cables, brackets and neighbouring hoses separately. Count hose sections through the tie plane before deleting a redundant bundle tie. Several tubes can share a connected mesh.

For a distributor connection, align the hose end plane to the matching socket and check insertion at every vertex around the opening. A centred hose can leave a wedge of daylight if the two planes differ. Check the next bend for crossings throughout the animation. When the hose and tie share a normal atlas, sample a flat region for the tie and retain the ribbed region on the hose. Check the [Blender shading defaults](../general-tooling-and-setup/blender/setup-and-preferences.md) after reopening the master.
