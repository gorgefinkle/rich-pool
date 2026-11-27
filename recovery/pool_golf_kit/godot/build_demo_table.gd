@tool
extends EditorScript
## Drops a ready-made pool table (GridMap) into the scene you currently have open.
## Run build_mesh_library.gd first. Open a 3D scene, then File > Run on this script.

const LIB_PATH := "res://pool_golf_kit/pool_kit_meshlibrary.res"
const COLS := 7  # keep odd so a side pocket lands in the middle
const ROWS := 3


func _run() -> void:
	var root := get_scene()
	if root == null:
		push_error("Open a 3D scene first, then run this script.")
		return
	var lib := load(LIB_PATH) as MeshLibrary
	if lib == null:
		push_error("MeshLibrary not found. Run build_mesh_library.gd first.")
		return

	var gm := GridMap.new()
	gm.name = "PoolTableDemo"
	gm.mesh_library = lib
	gm.cell_size = Vector3(0.5, 0.5, 0.5)
	gm.cell_center_y = false  # mesh origin y=0 (the felt surface) sits on the cell floor
	root.add_child(gm)
	gm.owner = root

	var mid := int(COLS / 2.0)
	for j in ROWS:        # j = 0 is the back row (-Z)
		for i in COLS:
			var back := j == 0
			var front := j == ROWS - 1
			var left := i == 0
			var right := i == COLS - 1
			var piece := "felt_tile"
			var quarter_turns := 0   # rotation about +Y in 90-degree steps
			if back and left:
				piece = "pocket_corner_leg"; quarter_turns = 0
			elif back and right:
				piece = "pocket_corner_leg"; quarter_turns = 3
			elif front and left:
				piece = "pocket_corner_leg"; quarter_turns = 1
			elif front and right:
				piece = "pocket_corner_leg"; quarter_turns = 2
			elif back:
				piece = "pocket_side" if i == mid else "rail_straight"
				quarter_turns = 0
			elif front:
				piece = "pocket_side" if i == mid else "rail_straight"
				quarter_turns = 2
			elif left:
				piece = "rail_straight"; quarter_turns = 1
			elif right:
				piece = "rail_straight"; quarter_turns = 3
			var item := lib.find_item_by_name(piece)
			var rot := Basis(Vector3.UP, deg_to_rad(90.0 * quarter_turns))
			gm.set_cell_item(Vector3i(i, 0, j), item, gm.get_orthogonal_index_from_basis(rot))
	print("Placed %d x %d demo table." % [COLS, ROWS])