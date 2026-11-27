@tool
extends EditorScript
## Builds a MeshLibrary (for GridMap) from pool_table_kit.glb.
## Usage: open this script in Godot's Script editor, then File > Run (Ctrl+Shift+X).
## Copy the whole pool_golf_kit folder into your project root first (res://pool_golf_kit/).

const KIT_SCENE := "res://pool_golf_kit/pool_table_kit.glb"
const TEX_DIR := "res://pool_golf_kit/textures/"
const MATERIAL_PATH := "res://pool_golf_kit/pool_table_material.tres"
const OUT_LIBRARY := "res://pool_golf_kit/pool_kit_meshlibrary.res"

## Normal map is optional (its Y convention is unconfirmed). If bumps look inverted,
## select the PNG in the FileSystem dock > Import tab > enable "Normal Map Invert Y".
const USE_NORMAL_MAP := false
## Trimesh collision straight from the visual mesh. Fine to start with; for real
## ball physics you'll probably want simpler hand-made colliders (see README).
const ADD_COLLISION := true

const PIECES := [
	"felt_tile",
	"rail_straight",
	"rail_corner_convex",
	"rail_corner_concave",
	"pocket_corner",
	"pocket_corner_leg",
	"pocket_side",
	"leg",
]


func _make_material() -> StandardMaterial3D:
	var m := StandardMaterial3D.new()
	m.resource_name = "PoolTable"
	m.albedo_texture = load(TEX_DIR + "pool_table_basecolor_4k.jpg")
	m.roughness = 1.0
	m.roughness_texture = load(TEX_DIR + "pool_table_orm_2k.png")
	m.roughness_texture_channel = BaseMaterial3D.TEXTURE_CHANNEL_GREEN
	m.metallic = 0.0
	if USE_NORMAL_MAP:
		m.normal_enabled = true
		m.normal_texture = load(TEX_DIR + "pool_table_normal_2k.png")
	ResourceSaver.save(m, MATERIAL_PATH)
	return load(MATERIAL_PATH) as StandardMaterial3D


func _run() -> void:
	var packed := load(KIT_SCENE) as PackedScene
	if packed == null:
		push_error("Could not load %s - is the folder at res://pool_golf_kit/ ?" % KIT_SCENE)
		return
	var root := packed.instantiate()
	var mat := _make_material()
	var lib := MeshLibrary.new()
	var id := 0
	for piece_name in PIECES:
		var mi := root.find_child(piece_name, true, false) as MeshInstance3D
		if mi == null:
			push_warning("Piece not found in kit: %s" % piece_name)
			continue
		var mesh := mi.mesh.duplicate() as Mesh
		mesh.surface_set_material(0, mat)
		lib.create_item(id)
		lib.set_item_name(id, piece_name)
		lib.set_item_mesh(id, mesh)
		if ADD_COLLISION and piece_name != "leg":
			lib.set_item_shapes(id, [mesh.create_trimesh_shape(), Transform3D.IDENTITY])
		id += 1
	root.free()
	var err := ResourceSaver.save(lib, OUT_LIBRARY)
	if err == OK:
		print("Saved MeshLibrary with %d items -> %s" % [id, OUT_LIBRARY])
	else:
		push_error("Failed to save MeshLibrary (error %d)" % err)