import bpy
import math

print("=== DCC-02E OBJECT AUDIT FOR DCC-02F ===")
for obj in bpy.data.objects:
    print(f"\nObject: {obj.name}, Type: {obj.type}, Parent: {obj.parent.name if obj.parent else None}")
    if obj.type == 'MESH':
        m = obj.data
        verts = len(m.vertices)
        edges = len(m.edges)
        polys = len(m.polygons)
        quads = sum(1 for p in m.polygons if len(p.vertices) == 4)
        tris = sum(1 for p in m.polygons if len(p.vertices) == 3)
        ngons = sum(1 for p in m.polygons if len(p.vertices) > 4)
        
        # Bounding box in world coordinates
        bbox = [obj.matrix_world @ v.co for v in m.vertices]
        min_x = min(v.x for v in bbox) if bbox else 0
        max_x = max(v.x for v in bbox) if bbox else 0
        min_y = min(v.y for v in bbox) if bbox else 0
        max_y = max(v.y for v in bbox) if bbox else 0
        min_z = min(v.z for v in bbox) if bbox else 0
        max_z = max(v.z for v in bbox) if bbox else 0
        
        # Shape keys
        sk_names = [kb.name for kb in m.shape_keys.key_blocks] if m.shape_keys else []
        
        print(f"  Verts: {verts}, Edges: {edges}, Polys: {polys} (Quads: {quads}, Tris: {tris}, NGons: {ngons})")
        print(f"  Bounds X: [{min_x:.3f}, {max_x:.3f}], Y: [{min_y:.3f}, {max_y:.3f}], Z: [{min_z:.3f}, {max_z:.3f}]")
        print(f"  Dimensions: X={max_x-min_x:.3f}, Y={max_y-min_y:.3f}, Z={max_z-min_z:.3f}")
        print(f"  Materials: {[mat.name for mat in m.materials if mat]}")
        print(f"  Modifiers: {[mod.name + ' (' + mod.type + ')' for mod in obj.modifiers]}")
        print(f"  Shape keys: {sk_names}")

# Now inspect the neck interface vertices in all mesh objects
print("\n=== NECK INTERFACE INSPECTION (Z ~ 104.0 cm / 1.04 m) ===")
for obj in bpy.data.objects:
    if obj.type == 'MESH':
        m = obj.data
        neck_verts = []
        for v in m.vertices:
            wco = obj.matrix_world @ v.co
            if abs(wco.z - 1.04) < 0.005 or abs(wco.z - 104.0) < 0.5:
                neck_verts.append((v.index, wco))
        if neck_verts:
            print(f"Object {obj.name} has {len(neck_verts)} vertices near Z=104:")
            radii = []
            for idx, wco in neck_verts:
                # Assuming center at X=0, Y=?
                r = math.sqrt(wco.x**2 + wco.y**2)
                radii.append(r)
                print(f"  v[{idx}]: X={wco.x:.4f}, Y={wco.y:.4f}, Z={wco.z:.4f}, R_origin={r:.4f}")
            print(f"  Mean radius from origin: {sum(radii)/len(radii):.4f}")

# Check orientation: which Y is forward?
print("\n=== ORIENTATION & AXIS CHECK ===")
for obj in bpy.data.objects:
    if obj.type == 'MESH' and ('Head' in obj.name or 'Face' in obj.name or 'Naruto' in obj.name):
        m = obj.data
        # find vertex with highest Z and min/max Y
        bbox = [(obj.matrix_world @ v.co) for v in m.vertices]
        if bbox:
            min_y_v = min(bbox, key=lambda v: v.y)
            max_y_v = max(bbox, key=lambda v: v.y)
            max_z_v = max(bbox, key=lambda v: v.z)
            min_z_v = min(bbox, key=lambda v: v.z)
            print(f"Object {obj.name}:")
            print(f"  Min Y vertex: ({min_y_v.x:.3f}, {min_y_v.y:.3f}, {min_y_v.z:.3f})")
            print(f"  Max Y vertex: ({max_y_v.x:.3f}, {max_y_v.y:.3f}, {max_y_v.z:.3f})")
            print(f"  Max Z vertex: ({max_z_v.x:.3f}, {max_z_v.y:.3f}, {max_z_v.z:.3f})")
            print(f"  Min Z vertex: ({min_z_v.x:.3f}, {min_z_v.y:.3f}, {min_z_v.z:.3f})")

