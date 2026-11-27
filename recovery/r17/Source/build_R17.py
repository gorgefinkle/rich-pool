#!/usr/bin/env python3
"""R17 - repair green texels on LEGACY BODY ATLAS; no geometry or UV edits.

R16 corrected exactly 2 faces but other faces, especially at section ends,
still sampled green atlas islands. Green felt is a SEPARATE original group and
must be unaffected. We remove green from only the original wood/iron atlas.
The pocket irons' non-green/black pixels and all 3D geometry are unchanged.
"""
from pathlib import Path
import json
import numpy as np
import trimesh
from PIL import Image
from scipy.ndimage import binary_dilation

O = Path('/mnt/data/PoolBoy_R17_Fix_EndGreen')
O.mkdir(exist_ok=True)
S = Path('/mnt/data/PoolBoy_R16_GreenStrip_FIX')
NAME = 'OriginalBodyAndPocketIrons_HiRes'
files = {
    'SidePocketTile': S / 'SM_SidePocketTile_R16_NoGreenStreak.glb',
    'CornerTile': S / 'SM_CornerTile_R16_NoGreenStreak.glb'
}
qa = {}
out_scenes = {}

def woodify(im):
    a = np.asarray(im.convert('RGB')).copy()
    h, w = a.shape[:2]
    r, g, b = [a[:, :, q].astype(np.float32) for q in range(3)]
    mask = (g > r * 1.16) & (g > b * 1.12) & (g > 35)
    mask = binary_dilation(mask, iterations=2)
    wood = a[710:955, 350:950, :].copy()
    wr, wg, wb = [wood[:, :, q].astype(np.float32) for q in range(3)]
    assert np.sum((wg > wr * 1.15) & (wg > wb * 1.1)) < 20, 'Wood donor patch contains green'
    yy, xx = np.indices((h, w), dtype=np.int32)
    src_y = (yy // 2 + (xx // 130) * 7) % wood.shape[0]
    src_x = (xx // 2 + (yy // 150) * 19) % wood.shape[1]
    a[mask] = wood[src_y[mask], src_x[mask]]
    return Image.fromarray(a, 'RGB'), int(mask.sum()), int(h * w)

for kind, p in files.items():
    s = trimesh.load(p, force='scene')
    orig = s.geometry[NAME]
    im = orig.visual.material.baseColorTexture
    new, n, tot = woodify(im)
    mat = orig.visual.material.copy()
    mat.baseColorTexture = new
    patch = orig.copy()
    patch.visual.material = mat
    dest = trimesh.Scene()
    for name, g in s.geometry.items():
        dest.add_geometry(patch if name == NAME else g.copy(), geom_name=name, node_name=name)
    path = O / ('SM_' + kind + '_R17_NoLegacyGreen.glb')
    path.write_bytes(dest.export('glb'))
    out_scenes[kind] = dest
    re = trimesh.load(path, force='scene')
    for name, g in s.geometry.items():
        q = re.geometry[name]
        assert np.allclose(q.vertices, g.vertices, atol=1e-7), name
        assert np.array_equal(q.faces, g.faces), name
        assert np.allclose(q.visual.uv, g.visual.uv, atol=1e-7), name
        if name != NAME:
            a = np.asarray(q.visual.material.baseColorTexture) if q.visual.material.baseColorTexture is not None else None
            b = np.asarray(g.visual.material.baseColorTexture) if g.visual.material.baseColorTexture is not None else None
            if a is not None:
                assert np.array_equal(a, b), name
    qa[kind] = {
        'source': str(p),
        'output': path.name,
        'legacy_basecolor_green_atlas_pixels_replaced': n,
        'total_texture_pixels': tot,
        'mesh_geometry_and_uv_unchanged': True,
        'other_materials_unchanged': True,
        'original_playfield_cushions_and_cups_unchanged': True
    }
    print('R17', kind, n, 'pixels corrected', path.stat().st_size, flush=True)

placements = [
    ('CornerTile', 'SW', (1, 1), (-.77104, -.337582, 0)),
    ('CornerTile', 'NW', (1, -1), (-.77104, .337582, 0)),
    ('CornerTile', 'SE', (-1, 1), (.77104, -.337582, 0)),
    ('CornerTile', 'NE', (-1, -1), (.77104, .337582, 0)),
    ('SidePocketTile', 'South', (1, 1), (0, -.337582, 0)),
    ('SidePocketTile', 'North', (1, -1), (0, .337582, 0))
]
assembled = trimesh.Scene()
for kind, name, reflect, pos in placements:
    for n, g in out_scenes[kind].geometry.items():
        m = g.copy()
        v = m.vertices.copy()
        v[:, :2] *= np.array(reflect)
        v += np.asarray(pos)
        m.vertices = v
        if reflect[0] * reflect[1] < 0:
            m.faces = m.faces[:, [0, 2, 1]]
        assembled.add_geometry(m, geom_name=name + '__' + n, node_name=name + '__' + n)
out = O / 'SM_SixTile_Tabletop_R17_NoLegacyGreen.glb'
out.write_bytes(assembled.export('glb'))
qa['assembled'] = {
    'file': out.name,
    'face_count': int(sum(len(g.faces) for g in assembled.geometry.values())),
    'placements': placements
}
(O / 'QA_R17.json').write_text(json.dumps(qa, indent=2))
print('R17 assembled', out.stat().st_size)