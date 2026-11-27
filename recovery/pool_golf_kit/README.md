# Pool Table Golf Kit (Godot 4, GridMap)

Modular tiles cut from the real "Old Pool Table" mesh (pool-table-billiard-table-with-cues-and-balls.zip).
Every tile is exactly **0.5 m x 0.5 m**, origin at the cell centre, **y = 0 is the felt surface**.
One shared material / one texture atlas for the whole kit.

## Pieces (canonical orientation: rails on -Z (back) and/or -X (left))
| Item | Rails on | Tris | Use |
|---|---|---:|---|
| felt_tile | none | 154 | open playing surface |
| rail_straight | -Z | 5,493 | straight wall (tiles endlessly along X/Z) |
| rail_corner_convex | -Z and -X | 10,253 | mitred outside corner, no pocket |
| rail_corner_concave | corner post | 1,648 | inside corner of an L-shape (felt + post) |
| pocket_corner | -Z and -X | 16,516 | corner pocket / hole |
| pocket_corner_leg | -Z and -X | 18,100 | same, with the turned leg underneath |
| pocket_side | -Z | 12,232 | middle-of-rail pocket / hole |
| leg | - | 1,584 | spare leg, origin = corner-cell centre (place by hand) |

Rotate in 90-degree steps about +Y:
- rail_straight / pocket_side: 0 = back, 1 = left, 2 = front, 3 = right
- corners: 0 = back-left, 1 = front-left, 2 = front-right, 3 = back-right

## Setup
1. Copy this folder into your project as `res://pool_golf_kit/`.
2. Run `godot/build_mesh_library.gd` from the Godot Script editor. It creates `pool_kit_meshlibrary.res`.
3. Add a GridMap using that MeshLibrary, cell size `(0.5, 0.5, 0.5)`, with Cell Center Y off.
4. Optionally run `godot/build_demo_table.gd` in an open 3D scene for a 7x3 demo table.

The kit is an earlier standalone asset pack, not the complete Poolgot game. The binary GLB, textures, and preview images are not included in this text-only recovery snapshot.