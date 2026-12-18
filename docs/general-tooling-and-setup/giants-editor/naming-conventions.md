---
---
# Naming Conventions

Naming conventions should be consistent between Blender, Giants Editor and XML. This is to allow for ease of traceability. 

For any and all objects in the Scenegraph, the following are examples of good practice for naming conventions: 

## Persisted Objects

- Camel case is widely accepted to be the best naming convention for objects in Giants Editor, Giants themselves use this standard.
- Example of Camel case: *vehicleShopTrigger*
- Giants also mix Camel case with Snake case, this is particularly useful when needing to switch contexts during naming of an object.
- Example of mixing Camel case and Snake case: *americanElm\_stage01*. Here they're using the underscore that Snake case brings to switch context from tree type to tree growth stage.

## Transient Objects

- Using block capitals for transient objects visually highlights them in the Scenegraph, allowing them to standout from persisted objects. This makes it more obvious when these objects are present, and so they can be addressed accordingly.
- Example of transient object naming: *SHEDTEST01*

## Numbering

- Giants Editor does not enforce unique naming of objects, unless the object is animated. However adding a sensible numbering system to any repeated object is good practice particularly on repeated objects. For example, a map will likely reuse the same fence or wall object multiple times, and so if there are any errors identified with individual sections of these objects, having a unique name will help to debug any issues. 
- Example of numbering: f*ieldGate7Bar\_14ft\_01, fieldGate7Bar\_14ft\_02*

## Level of Detail

- Suffixes are applied to object names in order to distinguish between different levels of detail. Objects that don't have LODs applied do not have a suffix. These suffixes are usually in block capitals, to make them more visible. 
- Example of LOD suffixes: *wallSegment01\_LOD0*, *wallSegment01\_LOD1*

## Collision Meshes

- Suffixes are applied to object names in order to distinguish between the main object itself, and the collision for that object.  Collisions are rendered by the game engine, and so simplified versions of the main object mesh should be made to reduce the cost to render. These suffixes are usually in block capitals, to make them more visible.
- Example of collision suffixes: *stoneBarnComplex01\_COL*

## Material Variations

- Identical objects with different materials should be differentiated by applying a material name suffix. As with number, this just helps further identify the object in any debug scenario. The name of the suffix should match the blender material name.
- Example of material variation suffixes: *wall\_stoneBlocks\_mat*, *wall\_redBricks\_mat*