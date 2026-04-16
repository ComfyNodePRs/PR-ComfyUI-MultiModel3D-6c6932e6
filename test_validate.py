"""Full validation script for ComfyUI-MultiModel3D nodes."""
import sys, os

node_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, node_dir)
os.chdir(node_dir)
import nodes as n

# Full validation
print("=== Node Registration ===")
for k, v in n.NODE_CLASS_MAPPINGS.items():
    print(f"  {k}: {v.__name__}")
    print(f"    CATEGORY: {v.CATEGORY}")
    print(f"    FUNCTION: {v.FUNCTION}")
    print(f"    RETURN_TYPES: {v.RETURN_TYPES}")
    print(f"    RETURN_NAMES: {v.RETURN_NAMES}")

# Test MergeGLB instantiation
mg = n.MergeGLB()
print("\n=== MergeGLB Test ===")
inp = mg.INPUT_TYPES()
print(f"  Required: {list(inp['required'].keys())}")
print(f"  Optional: {list(inp.get('optional', {}).keys())}")

# Test MultiModelViewer instantiation
mmv = n.MultiModelViewer()
print("\n=== MultiModelViewer Test ===")
inp2 = mmv.INPUT_TYPES()
print(f"  OUTPUT_NODE: {mmv.OUTPUT_NODE}")
print(f"  Required: {list(inp2['required'].keys())}")
print(f"  Optional: {list(inp2.get('optional', {}).keys())}")
print(f"  Hidden: {list(inp2.get('hidden', {}).keys())}")

# Test _get_model_info with a sample GLB
import trimesh, numpy as np, tempfile
scene = trimesh.Scene()
box1 = trimesh.creation.box(extents=[0.5, 0.5, 0.5])
scene.add_geometry(box1, node_name="0_body", geom_name="0_body_geom")
box2 = trimesh.creation.box(extents=[0.3, 0.3, 0.3])
T = np.eye(4)
T[1, 3] = 0.8
scene.add_geometry(box2, node_name="0_head", geom_name="0_head_geom", transform=T)
tmpdir = tempfile.mkdtemp()
glb = os.path.join(tmpdir, "test.glb")
scene.export(glb, file_type="glb")

info = mmv._get_model_info(glb)
print(f"\n  _get_model_info result: {len(info)} sub-models")
for m in info:
    print(f"    [{m['group']}] {m['display_name']} center={m['center']}")

print("\n=== All validation passed ===")
