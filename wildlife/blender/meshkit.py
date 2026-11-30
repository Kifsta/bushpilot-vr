"""Low-poly mesh helpers for Bush Pilot VR wildlife. Units are metres. Z-up, +Y forward."""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from mathutils import Matrix, Vector, Quaternion, Euler

# ---------------------------------------------------------------------------
# Colour helpers (sRGB 0-1 tuples)
# ---------------------------------------------------------------------------

def hex_rgb(h):
    h = h.strip().lstrip('#')
    return (int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0)


def mix(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)


# ---------------------------------------------------------------------------
# Accumulator
# ---------------------------------------------------------------------------

@dataclass
class MeshData:
    verts: list = field(default_factory=list)
    faces: list = field(default_factory=list)
    colors: list = field(default_factory=list)
    groups: dict = field(default_factory=dict)  # bone -> [vert index]

    def add_vert(self, p, color, bone):
        i = len(self.verts)
        self.verts.append(Vector((float(p[0]), float(p[1]), float(p[2]))))
        self.colors.append(tuple(color) if len(color) == 3 else tuple(color[:3]))
        self.groups.setdefault(bone, []).append(i)
        return i

    def add_face(self, *idx):
        if len(idx) == 3:
            self.faces.append(tuple(idx))
        elif len(idx) == 4:
            a, b, c, d = idx
            self.faces.append((a, b, c))
            self.faces.append((a, c, d))
        else:
            raise ValueError('faces must be 3 or 4 indices')

    def tri_count(self):
        return len(self.faces)

    def merge(self, other):
        off = len(self.verts)
        self.verts.extend(other.verts)
        self.colors.extend(other.colors)
        self.faces.extend(tuple(i + off for i in f) for f in other.faces)
        for bone, ids in other.groups.items():
            self.groups.setdefault(bone, []).extend(i + off for i in ids)
        return self

    def transformed(self, matrix, bone_map=None):
        out = MeshData()
        out.verts = [matrix @ v for v in self.verts]
        out.faces = list(self.faces)
        out.colors = list(self.colors)
        for bone, ids in self.groups.items():
            out.groups[bone_map.get(bone, bone) if bone_map else bone] = list(ids)
        return out

    def rebone(self, src, dst):
        ids = self.groups.pop(src, [])
        self.groups.setdefault(dst, []).extend(ids)
        return self


def xform(loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1)):
    """rot is Euler XYZ in radians."""
    return (
        Matrix.Translation(Vector(loc))
        @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        @ Matrix.Diagonal((*scale, 1.0))
    )


def mirror_x(md, bone_map):
    """Mirror a left-side mesh across X=0 and remap bones (e.g. .L -> .R)."""
    m = Matrix.Diagonal((-1.0, 1.0, 1.0, 1.0))
    out = md.transformed(m, bone_map)
    # flipping X reverses winding
    out.faces = [(a, c, b) for a, b, c in out.faces]
    return out


# ---------------------------------------------------------------------------
# Primitives
# ---------------------------------------------------------------------------

def add_box(md, center, size, color, bone, rot=(0, 0, 0), taper=(1, 1, 1)):
    """Axis-aligned box, then rotated. size is full extents. taper scales the +Y face."""
    sx, sy, sz = (s * 0.5 for s in size)
    tx, ty, tz = taper
    # eight corners, -Y face unscaled, +Y face tapered
    local = [
        Vector((-sx, -sy, -sz)),
        Vector((sx, -sy, -sz)),
        Vector((sx, -sy, sz)),
        Vector((-sx, -sy, sz)),
        Vector((-sx * tx, sy, -sz * tz)),
        Vector((sx * tx, sy, -sz * tz)),
        Vector((sx * tx, sy, sz * tz)),
        Vector((-sx * tx, sy, sz * tz)),
    ]
    M = xform(center, rot)
    ids = [md.add_vert(M @ p, color, bone) for p in local]
    # faces: -Y +Y +X -X +Z -Z
    quads = [
        (0, 3, 2, 1),  # -Y
        (4, 5, 6, 7),  # +Y
        (1, 2, 6, 5),  # +X
        (0, 4, 7, 3),  # -X
        (3, 7, 6, 2),  # +Z
        (0, 1, 5, 4),  # -Z
    ]
    for q in quads:
        md.add_face(*(ids[i] for i in q))
    return ids


def add_cyl(md, p0, p1, r0, r1, color, bone, segs=6, cap=True, up_hint=None, color_fn=None):
    """Tapered cylinder from p0 to p1.

    color_fn(t, angle, pos) -> rgb, with t=0 at p0 and t=1 at p1.
    """
    p0, p1 = Vector(p0), Vector(p1)
    axis = p1 - p0
    length = axis.length
    if length < 1e-9:
        return []
    axis.normalize()
    hint = Vector(up_hint) if up_hint is not None else Vector((0, 0, 1))
    if abs(axis.dot(hint)) > 0.9:
        hint = Vector((1, 0, 0))
    side = axis.cross(hint).normalized()
    up = side.cross(axis).normalized()
    ring0, ring1 = [], []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        d = math.cos(a) * side + math.sin(a) * up
        pos0, pos1 = p0 + d * r0, p1 + d * r1
        c0 = c1 = color
        if color_fn is not None:
            c0 = color_fn(0.0, a, pos0) or color
            c1 = color_fn(1.0, a, pos1) or color
        ring0.append(md.add_vert(pos0, c0, bone))
        ring1.append(md.add_vert(pos1, c1, bone))
    for i in range(segs):
        j = (i + 1) % segs
        md.add_face(ring0[i], ring0[j], ring1[j], ring1[i])
    if cap:
        c0 = md.add_vert(p0, color, bone)
        c1 = md.add_vert(p1, color, bone)
        for i in range(segs):
            j = (i + 1) % segs
            md.add_face(c0, ring0[j], ring0[i])
            md.add_face(c1, ring1[i], ring1[j])
    return ring0 + ring1


def add_ellipsoid(md, center, radii, color, bone, seg_u=10, seg_v=6, rot=(0, 0, 0),
                  color_fn=None, clip_fn=None):
    """UV ellipsoid. color_fn(local_unit_vec, pos) -> rgb or None (use default).
    clip_fn(local_unit) -> False to skip a vertex (not used; kept for hooks)."""
    M = xform(center, rot)
    rx, ry, rz = radii
    rows = []
    for v in range(seg_v + 1):
        phi = math.pi * v / seg_v  # 0..pi
        row = []
        sp, cp = math.sin(phi), math.cos(phi)
        for u in range(seg_u):
            th = 2 * math.pi * u / seg_u
            ct, st = math.cos(th), math.sin(th)
            local = Vector((rx * sp * ct, ry * sp * st, rz * cp))
            unit = Vector((sp * ct, sp * st, cp))
            pos = M @ local
            col = color
            if color_fn is not None:
                c2 = color_fn(unit, local)
                if c2 is not None:
                    col = c2
            row.append(md.add_vert(pos, col, bone))
        rows.append(row)
    for v in range(seg_v):
        for u in range(seg_u):
            u2 = (u + 1) % seg_u
            a, b = rows[v][u], rows[v][u2]
            c, d = rows[v + 1][u2], rows[v + 1][u]
            if v == 0:
                md.add_face(a, c, d)  # degenerate top: a==near pole but distinct u
            elif v == seg_v - 1:
                md.add_face(a, b, c)
            else:
                md.add_face(a, b, c, d)
    return rows


def add_disc(md, center, normal, radius, color, bone, segs=8, filled=True):
    n = Vector(normal).normalized()
    hint = Vector((0, 1, 0)) if abs(n.dot(Vector((0, 0, 1)))) > 0.9 else Vector((0, 0, 1))
    side = n.cross(hint).normalized()
    up = n.cross(side).normalized()
    c = Vector(center)
    ids = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        ids.append(md.add_vert(c + (math.cos(a) * side + math.sin(a) * up) * radius, color, bone))
    if filled:
        mid = md.add_vert(c, color, bone)
        for i in range(segs):
            md.add_face(mid, ids[i], ids[(i + 1) % segs])
    return ids


def add_prism(md, outline, thickness_axis, thickness, color, bone, both_ways=True):
    """Extrude a 3D outline (list of Vectors in a plane) along thickness_axis."""
    axis = Vector(thickness_axis).normalized()
    t0 = -0.5 * thickness if both_ways else 0.0
    t1 = 0.5 * thickness if both_ways else thickness
    a_ids, b_ids = [], []
    for p in outline:
        p = Vector(p)
        a_ids.append(md.add_vert(p + axis * t0, color, bone))
        b_ids.append(md.add_vert(p + axis * t1, color, bone))
    n = len(outline)
    # cap A (reverse winding), cap B
    if n >= 3:
        for i in range(1, n - 1):
            md.add_face(a_ids[0], a_ids[i + 1], a_ids[i])
            md.add_face(b_ids[0], b_ids[i], b_ids[i + 1])
    for i in range(n):
        j = (i + 1) % n
        md.add_face(a_ids[i], a_ids[j], b_ids[j], b_ids[i])
    return a_ids, b_ids


def add_eye(md, center, normal, radius, iris, pupil, bone, pupil_ratio=0.45):
    """Family-look eye: a disc iris with a darker pupil, slightly proud of the surface."""
    n = Vector(normal).normalized()
    c = Vector(center) + n * (radius * 0.15)
    add_disc(md, c, n, radius, iris, bone, segs=8, filled=True)
    add_disc(md, c + n * (radius * 0.04), n, radius * pupil_ratio, pupil, bone, segs=6, filled=True)


# ---------------------------------------------------------------------------
# Blender conversion
# ---------------------------------------------------------------------------

def to_blender_mesh(name, md):
    import bpy
    mesh = bpy.data.meshes.new(name)
    # from_pydata wants tuples
    verts = [tuple(v) for v in md.verts]
    mesh.from_pydata(verts, [], [tuple(f) for f in md.faces])
    mesh.update()
    for p in mesh.polygons:
        p.use_smooth = False
    attr = mesh.color_attributes.new(name="Color", type='FLOAT_COLOR', domain='POINT')
    for i, c in enumerate(md.colors):
        r, g, b = c
        attr.data[i].color = (r, g, b, 1.0)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    # vertex groups
    for bone, ids in md.groups.items():
        vg = obj.vertex_groups.new(name=bone)
        if ids:
            vg.add(list(ids), 1.0, 'REPLACE')
    return obj


def make_flat_material(name="WildlifeFlat"):
    import bpy
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled')
    vc = nt.nodes.new('ShaderNodeVertexColor')
    vc.layer_name = "Color"
    bsdf.inputs['Roughness'].default_value = 0.82
    if 'Metallic' in bsdf.inputs:
        bsdf.inputs['Metallic'].default_value = 0.0
    if 'Specular IOR Level' in bsdf.inputs:
        bsdf.inputs['Specular IOR Level'].default_value = 0.15
    elif 'Specular' in bsdf.inputs:
        bsdf.inputs['Specular'].default_value = 0.15
    nt.links.new(vc.outputs['Color'] if 'Color' in vc.outputs else vc.outputs[0], bsdf.inputs['Base Color'])
    nt.links.new(bsdf.outputs[0], out.inputs['Surface'])
    return mat


# ---------------------------------------------------------------------------
# Armature
# ---------------------------------------------------------------------------

@dataclass
class BoneSpec:
    name: str
    head: tuple
    tail: tuple
    parent: str | None = None


def make_armature(name, bones: list[BoneSpec]):
    import bpy
    arm = bpy.data.armatures.new(name + "_rig")
    arm.display_type = 'OCTAHEDRAL'
    obj = bpy.data.objects.new(name + "_rig", arm)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode='EDIT')
    ebones = {}
    for b in bones:
        eb = arm.edit_bones.new(b.name)
        eb.head = Vector(b.head)
        eb.tail = Vector(b.tail)
        if (eb.tail - eb.head).length < 1e-5:
            eb.tail = eb.head + Vector((0, 0, 0.05))
        ebones[b.name] = eb
    for b in bones:
        if b.parent:
            ebones[b.name].parent = ebones[b.parent]
            ebones[b.name].use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
    return obj


def bind_mesh(mesh_obj, arm_obj, mat=None):
    import bpy
    if mat is not None:
        if mesh_obj.data.materials:
            mesh_obj.data.materials[0] = mat
        else:
            mesh_obj.data.materials.append(mat)
    mesh_obj.parent = arm_obj
    mod = mesh_obj.modifiers.new("Armature", 'ARMATURE')
    mod.object = arm_obj
    mod.use_vertex_groups = True
    return mesh_obj


def bbox_of(md: MeshData):
    xs, ys, zs = zip(*((v.x, v.y, v.z) for v in md.verts))
    mn = Vector((min(xs), min(ys), min(zs)))
    mx = Vector((max(xs), max(ys), max(zs)))
    return mn, mx, mx - mn


def measured_length(md: MeshData):
    """Y extent (forward axis): used as bill-to-tail / nose-to-rump check."""
    _, _, size = bbox_of(md)
    return size


def clear_scene():
    import bpy
    bpy.ops.object.select_all(action='SELECT')
    if bpy.data.objects:
        bpy.ops.object.delete()
    for block in (bpy.data.meshes, bpy.data.armatures, bpy.data.materials, bpy.data.actions, bpy.data.cameras, bpy.data.lights):
        for item in list(block):
            block.remove(item)
