from pathlib import Path
import vtk

O = Path('/mnt/data/PoolBoy_R17_Fix_EndGreen')
S = Path('/mnt/data/PoolBoy_R16_GreenStrip_FIX')
views = [
    ('01_side_R16_before_REAL.png', S / 'SM_SidePocketTile_R16_NoGreenStreak.glb', (.12, -.95, 1.62), (0, -.22, .99), .31),
    ('02_side_R17_after_REAL.png', O / 'SM_SidePocketTile_R17_NoLegacyGreen.glb', (.12, -.95, 1.62), (0, -.22, .99), .31),
    ('03_right_end_R16_before_REAL.png', S / 'SM_SidePocketTile_R16_NoGreenStreak.glb', (.85, -.78, 1.49), (.365, -.2, 1), .18),
    ('04_right_end_R17_after_REAL.png', O / 'SM_SidePocketTile_R17_NoLegacyGreen.glb', (.85, -.78, 1.49), (.365, -.2, 1), .18),
    ('05_left_end_R16_before_REAL.png', S / 'SM_SidePocketTile_R16_NoGreenStreak.glb', (-.85, -.78, 1.49), (-.365, -.2, 1), .18),
    ('06_left_end_R17_after_REAL.png', O / 'SM_SidePocketTile_R17_NoLegacyGreen.glb', (-.85, -.78, 1.49), (-.365, -.2, 1), .18),
    ('07_corner_R17_after_REAL.png', O / 'SM_CornerTile_R17_NoLegacyGreen.glb', (-.65, -.96, 1.59), (-.22, -.18, .99), .32),
    ('08_assembled_R17_REAL.png', O / 'SM_SixTile_Tabletop_R17_NoLegacyGreen.glb', (-2.4, -2.15, 2.45), (0, 0, .92), 1.18),
    ('09_assembled_top_R17_REAL.png', O / 'SM_SixTile_Tabletop_R17_NoLegacyGreen.glb', (0, 0, 3.8), (0, 0, 1.0), 1.17)
]
for name, p, pos, target, scale in views:
    rw = vtk.vtkRenderWindow()
    rw.SetOffScreenRendering(True)
    rw.SetSize(1500, 1050)
    ren = vtk.vtkRenderer()
    rw.AddRenderer(ren)
    ren.SetBackground(.10, .115, .12)
    imp = vtk.vtkGLTFImporter()
    imp.SetFileName(str(p))
    imp.SetRenderWindow(rw)
    imp.Update()
    ren.SetAmbient(.48, .48, .48)
    ren.RemoveAllLights()
    for xyz, power, color in [
        ((1.3, -1.5, 3.5), 2.0, (1, .94, .88)),
        ((-2.2, 1.4, 2.4), 1.6, (.87, .92, 1)),
        ((1.3, 2.2, 3.4), 1.2, (1, 1, 1))
    ]:
        light = vtk.vtkLight()
        light.SetPosition(*xyz)
        light.SetFocalPoint(*target)
        light.SetColor(*color)
        light.SetIntensity(power)
        light.PositionalOff()
        ren.AddLight(light)
    cam = ren.GetActiveCamera()
    cam.ParallelProjectionOn()
    cam.SetViewUp(0, 1, 0) if 'top_R17' in name else cam.SetViewUp(0, 0, 1)
    cam.SetPosition(*pos)
    cam.SetFocalPoint(*target)
    cam.SetParallelScale(scale)
    ren.ResetCameraClippingRange()
    rw.Render()
    filename = O / name
    capture = vtk.vtkWindowToImageFilter()
    capture.SetInput(rw)
    capture.ReadFrontBufferOff()
    capture.Update()
    writer = vtk.vtkPNGWriter()
    writer.SetFileName(str(filename))
    writer.SetInputConnection(capture.GetOutputPort())
    writer.Write()
    rw.Finalize()
    print(name, filename.stat().st_size, flush=True)