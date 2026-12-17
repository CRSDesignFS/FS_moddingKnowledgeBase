# Find a fix by symptom

Start with the first place the problem appears. If a door clips in Blender, check its dimensions there before changing an export setting.

| Symptom | First check |
| --- | --- |
| Wall overlaps the door | [Measure the outside of the frame](../blender/openings.md) |
| A wall seam opens at a distance | [Compare the two LODs](../blender/lod.md) |
| Snow appears inside | [Check UV1 and preserve UV2](../shaders/snow.md) |
| Road lines vanish as the view turns | [Test Dithered](../shaders/decals.md) |
| Trees remain crowded after a rule change | [Start with a cleared patch](../giants-editor/spacing.md) |
| A strip of foliage is missing | [Check the rule parent](../mapping/foliage.md) |
| Reversing a fence moves the gate post | [Keep the curve direction](../scripting/fences.md) |

## If the fix does not reproduce

Record the software version, the affected object, one setting you changed and the result. Include before and after views from the same position. Report Blender, GIANTS Editor and in-game checks separately.

[Submit a correction](../contribute.md) or [review the confirmed modelling rules](../../Knowledge/Standards.md).
