from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from vtkmodules import vtkRenderingOpenGL2
from vtkmodules.util.numpy_support import vtk_to_numpy
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkCellArray, vtkPolyData
from vtkmodules.vtkFiltersCore import vtkPolyDataNormals
from vtkmodules.vtkRenderingCore import (vtkActor, vtkLight, vtkPolyDataMapper,
    vtkRenderer, vtkRenderWindow, vtkWindowToImageFilter)


def actor(shape, color):
    vertices, triangles = shape.tessellate(.09, .22)
    points, cells = vtkPoints(), vtkCellArray()
    for point in vertices:
        points.InsertNextPoint(*point.toTuple())
    for triangle in triangles:
        cells.InsertNextCell(3)
        for index in triangle:
            cells.InsertCellPoint(index)
    mesh = vtkPolyData()
    mesh.SetPoints(points)
    mesh.SetPolys(cells)
    normals = vtkPolyDataNormals()
    normals.SetInputData(mesh)
    normals.ConsistencyOn()
    mapper = vtkPolyDataMapper()
    mapper.SetInputConnection(normals.GetOutputPort())
    result = vtkActor()
    result.SetMapper(mapper)
    material = result.GetProperty()
    material.SetColor(*color)
    material.SetAmbient(.23)
    material.SetDiffuse(.76)
    material.SetSpecular(.18)
    material.SetSpecularPower(22)
    return result


def shot(objects, width, height, exploded=False):
    renderer = vtkRenderer()
    renderer.SetBackground(.042, .056, .102)
    renderer.SetBackground2(.13, .084, .18)
    renderer.GradientBackgroundOn()
    for name, shape, color in objects:
        item = actor(shape, color)
        if exploded:
            dz = (23 if name in ('pair-button', 'status-lens') else 15
                  if name in ('top', 'badge paint') or name.startswith('accent') else -11 if name == 'base' else 0)
            item.SetPosition(0, 0, dz)
        renderer.AddActor(item)
    focus = (0, 34, 8 if exploded else 2)
    camera = renderer.GetActiveCamera()
    camera.SetFocalPoint(*focus)
    camera.SetPosition(79, -34 if exploded else -39, 79 if exploded else 83)
    camera.SetViewUp(0, 0, 1)
    camera.ParallelProjectionOn()
    camera.SetParallelScale(36 if exploded else 30)
    renderer.SetAutomaticLightCreation(False)
    for pos, color, power in [((10,-35,85),(1,.94,.95),.92),
                              ((-35,65,47),(.58,.70,1),.38),
                              ((70,37,35),(1,.78,.89),.20)]:
        light = vtkLight()
        light.SetPosition(*pos)
        light.SetFocalPoint(*focus)
        light.SetColor(*color)
        light.SetIntensity(power)
        renderer.AddLight(light)
    renderer.ResetCameraClippingRange()
    window = vtkRenderWindow()
    window.SetOffScreenRendering(1)
    window.SetShowWindow(False)
    window.SetMultiSamples(8)
    window.SetSize(width, height)
    window.AddRenderer(renderer)
    window.Render()
    capture = vtkWindowToImageFilter()
    capture.SetInput(window)
    capture.ReadFrontBufferOff()
    capture.Update()
    data = vtk_to_numpy(capture.GetOutput().GetPointData().GetScalars())
    image = Image.fromarray(np.flipud(data.reshape(height, width, 3)).copy())
    window.Finalize()
    return image


def render(scene, path):
    canvas = Image.new('RGB', (1640, 1000), '#0a1020')
    draw = ImageDraw.Draw(canvas)
    fonts = Path('C:/Windows/Fonts')
    regular = lambda size: ImageFont.truetype(str(fonts / 'segoeui.ttf'), size)
    bold = lambda size: ImageFont.truetype(str(fonts / 'segoeuib.ttf'), size)
    draw.text((64, 48), 'D S 5   /   W I R E L E S S   L I N K', font=bold(22), fill='#b0a3f8')
    draw.text((59, 83), 'NEON CIRCUIT', font=bold(75), fill='#f0f4ff')
    draw.text((65, 178), 'DS5Dongle  /  BL616 V1 enclosure', font=regular(24), fill='#b5bfd9')
    draw.rounded_rectangle((1345, 66, 1575, 118), radius=24, fill='#213151')
    draw.text((1460, 91), 'PROTOTYPE   /   01', font=bold(17), fill='#e2eaff', anchor='mm')
    canvas.paste(shot(scene, 966, 597), (64, 248))
    canvas.paste(shot(scene, 526, 597, exploded=True), (1050, 248))
    draw.text((91, 272), '01   ASSEMBLED', font=bold(18), fill='#d5cbff')
    draw.text((1077, 272), '02   EXPLODED', font=bold(18), fill='#d5cbff')
    draw.text((64, 887), 'Pearl shell  /  Midnight base  /  Ice blue status', font=bold(26), fill='#e7edff')
    draw.text((64, 930), 'Sunset channels shown with optional color fill', font=regular(20), fill='#aebad7')
    for index, color in enumerate(('#7051d9', '#db358d', '#f75487', '#ff7666', '#ffae64')):
        draw.rounded_rectangle((1300+index*55, 903, 1345+index*55, 913), radius=4, fill=color)
    canvas.save(path / 'neon-circuit-preview.png')
