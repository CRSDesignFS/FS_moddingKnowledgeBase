"""Read-only Blender 5.3 audit. In Object Mode select mesh objects and run
from the Text Editor. Reports source mesh edges, not evaluated modifiers.
No add-ons, writes or undo needed. Test on a cube with one sharp and two
seams including the sharp. Expect 12 manifold edges and one seam-only edge.
"""
import bpy
import bmesh
from collections import Counter


def audit(obj, vertex_ids=None, uv_index=0):
    """Restrict to whole components by passing their vertex indices."""
    if obj.type != 'MESH' or obj.mode != 'OBJECT':
        raise ValueError('Expected a mesh in Object Mode')
    bm = bmesh.new()
    try:
        bm.from_mesh(obj.data)
        layers = bm.loops.layers.uv.values()
        uv = layers[uv_index] if layers else None
        counts = Counter()
        for edge in bm.edges:
            if vertex_ids is not None and not all(v.index in vertex_ids for v in edge.verts):
                continue
            if not edge.is_manifold:
                counts['boundary_or_nonmanifold'] += 1
                continue
            counts['manifold'] += 1
            counts['sharp'] += int(not edge.smooth)
            counts['seam'] += int(edge.seam)
            counts['seam_only'] += int(edge.seam and edge.smooth)
            if uv is None:
                continue
            a, b = edge.link_faces
            def point(face, vert):
                return next(loop[uv].uv for loop in face.loops if loop.vert == vert)
            split = any((point(a, v) - point(b, v)).length > 1e-6 for v in edge.verts)
            counts['uv_split'] += int(split)
            counts['sharp_without_uv_split'] += int(not edge.smooth and not split)
        if counts['manifold'] and counts['sharp'] == counts['manifold']:
            counts['review_all_sharp'] = 1
        return dict(counts)
    finally:
        bm.free()


if __name__ == '__main__':
    for obj in bpy.context.selected_objects:
        if obj.type == 'MESH':
            print(obj.name, audit(obj))
