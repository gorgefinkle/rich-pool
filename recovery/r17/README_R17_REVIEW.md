# Pool Boy R17: end-of-rail legacy green atlas correction — REVIEW ONLY

Baseline: R16 based on preferred R14 geometry. Rejected R15 intersection trimming is NOT included.

What changed:
- Legacy `OriginalBodyAndPocketIrons_HiRes` base-color atlas had additional green source pixels not reached by the 2-triangle UV edit in R16.
- Green pixels in that legacy wood/iron material were replaced using actual existing wood texture, without editing the green Fabric022 cloth texture.
- No mesh vertices, faces, UVs, material normal maps, collision meshes, pocket centers, cushion silhouettes, or the six-tile placements were changed.
- Reimport checks compare every triangle and UV with R16 and preserve other group textures byte-for-byte.

IMPORTANT LIMITATION: The independent green upholstery group still displays GREEN at the exposed physical tile cut edge in standalone tile views. That is genuine cushion cloth, not green sampled on wood. Those end cuts are intended to abut their neighboring tile; this pass does not rebuild the seam construction or hide the cloth at an isolated cut. If that is the green the reviewer means, this revision is not a complete correction. Do NOT count it as approved or final.

Included in the original ZIP: corner and side visual tiles, assembled six-tile review GLB, untouched collision tiles, source script and real VTK renders.
Unreal collision/gameplay was not tested. Material/displacement upgrade is independent.

The binary GLBs and preview images from the original ZIP are not part of this text-only recovery snapshot.