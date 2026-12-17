---
---
# Naming Conventions

For any and all objects in the Scenegraph, the following are examples of good practice for naming conventions: 

## Persisted Objects

- Camel case is widely accepted to be the best naming convention for objects in Giants Editor, Giants themselves use this standard.
- Example of Camel case: *vehicleShopTrigger*
- Giants also mix Camel case with Snake case, this is particularly useful when needing to switch contexts during naming of an object.
- Example of mixing Camel case and Snake case: *americanElm\_stage01*. Here they're using the underscore that Snake case brings to switch context from tree type to tree growth stage.

## Transient Objects

- Using block capitals for transient objects visually highlights them in the Scenegraph, allowing them to standout from persisted objects. This makes it more obvious when these objects are present, and so they can be addressed accordingly.
- Example of transient object naming: SHEDTEST01

## Numbering

- Giants Editor does not enforce unique naming of objects, unless the object is animated. However adding a sensible numbering system to any repeated object is good practice particularly on repeated objects. For example, a map will likely reuse the same fence or wall object multiple times, and so if there are any errors identified with individual sections of these objects, having a unique name will help to debug any issues. 
- Example of numbering: *fieldGate7Bar\_14ft\_02*