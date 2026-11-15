"""
NARUTO: ECHOES OF SHINOBI
PHASE DCC-01: NON-DESTRUCTIVE BLENDER HEAD SOURCE AUDIT
Script executed headlessly via Blender 4.2.3 LTS:
  blender.exe -b --python Scripts/dcc_audit_head_source.py

Strict Constraints:
- Non-destructive: Does NOT modify original B4 or historical milestone assets.
- Does NOT execute QuadriFlow, remeshing, sculpting, UV generation, or Unreal imports.
- Produces mesh diagnostics, 6 rendered camera angles, disposable working copy, and audit report.
"""

import os
import sys
import json
import math
import shutil
import bpy
import bmesh

PROJECT_DIR = r"C:\Projects\NARUTO_ECHOES-OF-SHINOBI"
SOURCE_OBJ = os.path.join(PROJECT_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_MilestoneB4_HeadStudy.obj")
SOURCE_GLB = os.path.join(PROJECT_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_MilestoneB4_HeadStudy.glb")
WORKING_COPY_BLEND = os.path.join(PROJECT_DIR, "Content", "SourceMeshes", "SK_Naruto_Genin_DCC_WorkingCopy.blend")
CAPTURES_DIR = os.path.join(PROJECT_DIR, "Docs", "Reports", "Captures")
REPORT_PATH = os.path.join(PROJECT_DIR, "Docs", "Reports", "DCC_HEAD_SOURCE_AUDIT.md")
ARTIFACT_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

os.makedirs(CAPTURES_DIR, exist_ok=True)
os.makedirs(ARTIFACT_DIR, exist_ok=True)

def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def audit_mesh_data(obj):
    mesh = obj.data
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    total_verts = len(bm.verts)
    total_edges = len(bm.edges)
    total_faces = len(bm.faces)

    tris_count = sum(1 for f in bm.faces if len(f.verts) == 3)
    quads_count = sum(1 for f in bm.faces if len(f.verts) == 4)
    ngons_count = sum(1 for f in bm.faces if len(f.verts) > 4)

    non_manifold_edges = sum(1 for e in bm.edges if not e.is_manifold)
    boundary_edges = sum(1 for e in bm.edges if e.is_boundary)
    wire_edges = sum(1 for e in bm.edges if e.is_wire)
    wire_verts = sum(1 for v in bm.verts if v.is_wire)

    # Connected components (islands)
    visited = set()
    islands = 0
    for v in bm.verts:
        if v not in visited:
            islands += 1
            queue = [v]
            visited.add(v)
            while queue:
                curr = queue.pop(0)
                for edge in curr.link_edges:
                    other = edge.other_vert(curr)
                    if other not in visited:
                        visited.add(other)
                        queue.append(other)

    dims = obj.dimensions
    bbox = [list(c) for c in obj.bound_box]

    uv_layers = [l.name for l in mesh.uv_layers]
    mat_slots = [s.name for s in obj.material_slots]

    bm.free()

    return {
        "object_name": obj.name,
        "vertex_count": total_verts,
        "edge_count": total_edges,
        "face_count": total_faces,
        "triangles": tris_count,
        "quads": quads_count,
        "ngons": ngons_count,
        "non_manifold_edges": non_manifold_edges,
        "boundary_edges": boundary_edges,
        "wire_edges": wire_edges,
        "wire_verts": wire_verts,
        "connected_components": islands,
        "dimensions_cm": {
            "width_x": round(float(dims.x), 2),
            "depth_y": round(float(dims.y), 2),
            "height_z": round(float(dims.z), 2)
        },
        "uv_layers": uv_layers,
        "material_slots": mat_slots
    }

def setup_studio_environment():
    scene = bpy.context.scene
    scene.render.engine = 'BLENDER_EEVEE_NEXT'
    scene.render.resolution_x = 640
    scene.render.resolution_y = 800
    scene.render.film_transparent = False

    # Warm Key Light (5400K daylight key)
    key_light_data = bpy.data.lights.new(name="Key_Sun", type='SUN')
    key_light_data.energy = 4.0
    key_light_data.color = (1.0, 0.94, 0.86)
    key_light_obj = bpy.data.objects.new(name="Key_Sun", object_data=key_light_data)
    key_light_obj.rotation_euler = (math.radians(45), math.radians(15), math.radians(35))
    scene.collection.objects.link(key_light_obj)

    # Soft Fill Light (Azure sky fill)
    fill_light_data = bpy.data.lights.new(name="Fill_Sun", type='SUN')
    fill_light_data.energy = 1.5
    fill_light_data.color = (0.75, 0.85, 1.0)
    fill_light_obj = bpy.data.objects.new(name="Fill_Sun", object_data=fill_light_data)
    fill_light_obj.rotation_euler = (math.radians(-30), math.radians(-20), math.radians(-120))
    scene.collection.objects.link(fill_light_obj)

    # Dark studio background
    world = bpy.data.worlds.new("StudioWorld")
    world.use_nodes = True
    bg_node = world.node_tree.nodes.get("Background")
    if bg_node:
        bg_node.inputs['Color'].default_value = (0.10, 0.12, 0.16, 1.0)
        bg_node.inputs['Strength'].default_value = 0.5
    scene.world = world

def create_camera(name, loc, rot_euler, fov_mm=85.0):
    cam_data = bpy.data.cameras.new(name=name)
    cam_data.lens = fov_mm
    cam_obj = bpy.data.objects.new(name=name, object_data=cam_data)
    cam_obj.location = loc
    cam_obj.rotation_euler = rot_euler
    bpy.context.scene.collection.objects.link(cam_obj)
    return cam_obj

def render_camera_view(cam_obj, output_filename):
    scene = bpy.context.scene
    scene.camera = cam_obj
    scene.render.filepath = os.path.join(CAPTURES_DIR, output_filename)
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {scene.render.filepath}")

    # Copy to artifact dir
    artifact_copy = os.path.join(ARTIFACT_DIR, output_filename)
    shutil.copyfile(scene.render.filepath, artifact_copy)

def main():
    print("=" * 60)
    print("STARTING DCC-01: NON-DESTRUCTIVE BLENDER HEAD SOURCE AUDIT")
    print(f"Blender Version: {bpy.app.version_string}")
    print(f"Source File: {SOURCE_OBJ}")
    print("=" * 60)

    reset_scene()

    # 1. Non-destructive import
    if not os.path.exists(SOURCE_OBJ):
        print(f"ERROR: Source file {SOURCE_OBJ} does not exist!")
        sys.exit(1)

    bpy.ops.wm.obj_import(filepath=SOURCE_OBJ)

    imported_objects = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
    print(f"Imported {len(imported_objects)} mesh object(s).")

    if not imported_objects:
        print("ERROR: No mesh objects found in source!")
        sys.exit(1)

    primary_obj = imported_objects[0]
    audit_results = audit_mesh_data(primary_obj)
    print("Mesh Audit Data:")
    print(json.dumps(audit_results, indent=2))

    # 2. Save separate disposable working copy
    bpy.ops.wm.save_as_mainfile(filepath=WORKING_COPY_BLEND, copy=True)
    print(f"Saved disposable working copy: {WORKING_COPY_BLEND}")
    shutil.copyfile(WORKING_COPY_BLEND, os.path.join(ARTIFACT_DIR, "SK_Naruto_Genin_DCC_WorkingCopy.blend"))

    # 3. Setup lighting and cameras
    setup_studio_environment()

    # Center of head is approx (X=0, Y=0, Z=124 cm)
    # Convert camera angles targeting (0, 0, 1.24) or (0, 0, 124) depending on scale
    # Check Z range of object
    z_min = min(v.co.z for v in primary_obj.data.vertices)
    z_max = max(v.co.z for v in primary_obj.data.vertices)
    z_center = (z_min + z_max) * 0.5
    print(f"Object Z Bounds: {z_min:.2f} to {z_max:.2f} cm (Center: {z_center:.2f} cm)")

    # Cameras targeting head center
    # Blender rotation: looking down -Y is rot_x = 90 deg
    cam_front = create_camera("Cam_Front", (0.0, 120.0, z_center), (math.radians(90), 0, math.radians(180)), fov_mm=85.0)
    cam_closeup = create_camera("Cam_Closeup", (0.0, 65.0, z_center - 2.0), (math.radians(90), 0, math.radians(180)), fov_mm=105.0)
    cam_3quarter = create_camera("Cam_ThreeQuarter", (75.0, 95.0, z_center + 3.0), (math.radians(88), math.radians(-3), math.radians(145)), fov_mm=85.0)
    cam_profile = create_camera("Cam_Profile", (120.0, 0.0, z_center), (math.radians(90), 0, math.radians(90)), fov_mm=85.0)
    cam_rear = create_camera("Cam_Rear", (0.0, -120.0, z_center), (math.radians(90), 0, 0), fov_mm=85.0)

    # Render standard camera angles
    render_camera_view(cam_closeup, "DCC_Audit_B4_Head_Closeup.png")
    render_camera_view(cam_front, "DCC_Audit_B4_Head_Front.png")
    render_camera_view(cam_3quarter, "DCC_Audit_B4_Head_ThreeQuarter.png")
    render_camera_view(cam_profile, "DCC_Audit_B4_Head_Profile.png")
    render_camera_view(cam_rear, "DCC_Audit_B4_Head_Rear.png")

    # Wireframe overlay render
    # Add wireframe modifier to a copy or display
    wire_mod = primary_obj.modifiers.new(name="AuditWire", type='WIREFRAME')
    wire_mod.thickness = 0.08
    wire_mod.use_replace = False
    render_camera_view(cam_3quarter, "DCC_Audit_B4_Head_Wireframe.png")
    primary_obj.modifiers.remove(wire_mod)

    # Write audit JSON summary for report generator
    summary_json = os.path.join(CAPTURES_DIR, "dcc_audit_summary.json")
    with open(summary_json, "w") as f:
        json.dump(audit_results, f, indent=2)

    print("DCC-01 Head Source Audit Completed Successfully.")

if __name__ == "__main__":
    main()

