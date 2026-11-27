# Poolgot source recovery status

## Current verified repository state

Target: `gorgefinkle/rich-pool`, branch `main`.

At the start of this import, the repository contained:
- `LICENSE`
- `godot_hand_in_ball.zip` (5,279,484 bytes; Git blob SHA `fe83eaf555c4c3ef60bf5323092c9733dca1a2f1`)

Both were left intact. The hand archive is present, but it has not yet been wired into the active Q-ball scene because the full game project source is not available in this session.

## Full project source that must be recovered

Latest known working project:
- Workspace: `R81I_work/project`
- Full archive: `Poolgot_R81I_P02_FeltCut_LOCAL_FULL_GODOT472_REVIEW_UNAPPROVED.zip`
- Prior archive size: approximately 200 MB
- Historical changed-files archive: `Poolgot_R81I_P02_FeltCut_LOCAL_CHANGED_FILES_ONLY_UNAPPROVED.zip`

Earlier complete baseline:
- `Poolgot_R39_Part1_Project_Materials_Bar.zip` (136 MiB)
- `Poolgot_R39_Part2_TableMeshes_DesignAssets.zip` (166 MiB)
- Both parts were previously extracted together and integrity-checked; 1,085 files were reported.

These were created in earlier temporary workspaces. Their prior sandbox paths are not available in this session, and Files could not retrieve their binary backing. The R81I source directory is not mounted here. Do not claim the project has been imported until the actual files are restored.

## What is actually accessible in this session

1. `pool_golf_kit.zip` — 16,873,826 bytes; an earlier standalone modular table kit, not a playable game project.
2. `PoolBoy_CourseBuilder_R17_EndGreenAtlas_FULL_REVIEW.zip` — 93,896,845 bytes; a table-geometry review bundle, not a playable game project.
3. The repository's `godot_hand_in_ball.zip` — retained in place.

The text/source files from the first two archives have been copied into `recovery/`. Their binary meshes, textures, previews, and complete ZIP archives have **not** been represented as uploaded.

## Tile decisions to preserve when R81I is restored

- **P01 corner pocket:** approved R80U geometry. Apply the R81I exposed play-bed side-cut felt treatment locally; do not alter the approved geometry.
- **P02 side pocket:** approved from the R80X direct-trimmed R80V geometry, with R81H walnut UV correction and R81I exposed play-bed side-cut felt treatment.
- **S01:** straight side wall.
- **F01:** filler.
- **iC01 / oc01:** inner / outer corner pieces; approval remains individual per piece.
- R81G raised-bumper felt treatment and R81C end-cap work remain unapproved. Do not silently include either as approved.
- The active Q-ball must use the exact `godot_hand_in_ball.zip` asset already in this repository. Integration and scene wiring remain pending until the real project files are restored.

## Non-destructive import requirements

- Keep all existing repository files.
- Restore the full project tree; do not substitute a tile kit for the game.
- Keep historical/review-only assets clearly labelled rather than deleting them.
- Preserve complete source, assets, scripts, and QA evidence, including incomplete work.
- Do not overwrite approved P01/P02 work with rejected experiments.