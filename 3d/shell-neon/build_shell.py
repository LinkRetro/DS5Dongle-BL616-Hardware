from pathlib import Path
import json
import sys

import cadquery as cq

OUTPUT = Path(__file__).resolve().parent
SOURCE = OUTPUT.parent / 'DS5Dongle-BL616-V1.STEP'
SEAM, BASE, FLOOR, CEILING, ROOF = 1.72, -3.6, -1.8, 5.05, 7.0
FRONT, BACK = 15.3, 65.0
SCREWS = [(-12.85, 32.0), (12.85, 32.0), (-12.85, 55.0), (12.85, 55.0)]
PROFILE = [(-9.4, FRONT), (9.4, FRONT), (12.5, 17.0), (12.5, 22.0), (15.4, 26.7),
           (15.4, 57.8), (12.1, BACK), (-11.6, BACK), (-15.4, 58.5),
           (-15.4, 29.7), (-12.7, 23.2), (-12.7, 17.0)]


def box(x0, x1, y0, y1, z0, z1):
    return cq.Solid.makeBox(x1-x0, y1-y0, z1-z0, cq.Vector(x0, y0, z0))


def cylinder(x, y, radius, z0, z1):
    return cq.Solid.makeCylinder(radius, z1-z0, cq.Vector(x, y, z0))


def polygon(points, z0, z1):
    return cq.Workplane('XY', origin=(0, 0, z0)).polyline(points).close().extrude(z1-z0).val()


def part(color, shape, name, assembly, scene):
    assembly.add(shape, name=name, color=cq.Color(*color))
    scene.append((name, shape, color))


def overlap(first, second):
    return sum(solid.Volume() for solid in first.intersect(second).Solids())


def dims(shape):
    bb = shape.BoundingBox()
    return [round(getattr(bb, key), 4) for key in ('xmin', 'xmax', 'ymin', 'ymax', 'zmin', 'zmax')]


def build():
    model = cq.importers.importStep(str(SOURCE)).val()
    switch, radio, led, plug, board = list(model)
    sx0, sx1, sy0, sy1, _, switch_top = dims(switch)
    bx0, bx1, by0, by1, _, board_top = dims(board)
    lx0, lx1, ly0, ly1, _, _ = dims(led)
    ux0, ux1, uy0, uy1, uz0, uz1 = dims(plug)
    sx, sy = (sx0+sx1)/2, (sy0+sy1)/2
    lx, ly = (lx0+lx1)/2, (ly0+ly1)/2

    outline = cq.Workplane(obj=polygon(PROFILE, BASE, ROOF)).edges('|Z').fillet(1.35)
    outline = outline.faces('>Z').edges().chamfer(0.95).faces('<Z').edges().chamfer(0.65).val()
    assert board.cut(outline).Volume() < 1e-5, 'PCB protrudes from enclosure outline'
    cavity = box(bx0-.43, bx1+.43, by0-.35, max(by1, dims(radio)[3])+.52, FLOOR, CEILING)
    usb_opening = box(ux0-.38, ux1+.38, FRONT-1, uy1+.35, uz0-.38, uz1+.38)
    body = outline.cut(cavity, usb_opening)
    bottom = body.intersect(box(-20, 20, FRONT-2, BACK+2, BASE-1, SEAM))
    lid = body.intersect(box(-20, 20, FRONT-2, BACK+2, SEAM, ROOF+1))

    for low, high in [(bx0-.1, bx0+1.1), (bx1-1.1, bx1+.1)]:
        for station in (25.5, 59.8):
            bottom = bottom.fuse(box(low, high, station-.85, station+.85, FLOOR-.10, 0))
            lid = lid.fuse(box(low, high, station-.80, station+.80, board_top+.18, CEILING+.15))

    for side in (-1, 1):
        for station in (34.5, 48.0):
            outer = -10.90 if side < 0 else 10.78
            tip = outer + side*.95
            x0, x1 = sorted((outer, tip))
            bottom = bottom.fuse(box(x0, x1, station-1.65, station+1.65, SEAM-.27, SEAM+.90))
            lid = lid.cut(box(x0-.22, x1+.22, station-1.87, station+1.87, SEAM-.01, SEAM+1.1))

    for x, y in SCREWS:
        bottom = bottom.cut(cylinder(x, y, 1.08, BASE-.1, SEAM+.05),
                            cylinder(x, y, 1.94, BASE-.1, BASE+1.55))
        lid = lid.cut(cylinder(x, y, .81, SEAM-.05, SEAM+3.05))

    lid = lid.cut(cylinder(sx, sy, 2.30, CEILING-.1, ROOF+.1),
                  cylinder(sx, sy, 3.10, SEAM-.1, CEILING),
                  cq.Solid.makeCone(2.30, 2.72, .42, cq.Vector(sx, sy, ROOF-.42)),
                  cylinder(lx, ly, 1.57, CEILING-.1, ROOF+.1))
    cap = cylinder(sx, sy, 2.12, 4.77, ROOF-.15).fuse(
        cylinder(sx, sy, 2.85, 4.15, 4.80), cylinder(sx, sy, .72, switch_top+.30, 4.19))
    cap = cq.Workplane(obj=cap).faces('>Z').edges().chamfer(.24).val()
    lens = cylinder(lx, ly, 1.44, 5.15, ROOF+.04).fuse(cylinder(lx, ly, 1.87, ROOF, ROOF+.36))
    lens = cq.Workplane(obj=lens).faces('>Z').edges().chamfer(.20).val()

    grooves = [
        [(8.2, 28), (9.6, 29.2), (9.6, 50), (6.1, 56), (5.2, 56), (8.2, 49)],
        [(-10.5, 33.7), (-9.3, 33.7), (-9.3, 49.2), (-5.6, 56.7), (-6.7, 56.7), (-10.5, 50)],
        [(-4.5, 56.0), (4.7, 56.0), (4.2, 57.0), (-5, 57.0)],
        [(-5.4, 57.9), (3.7, 57.9), (3.2, 58.9), (-5.9, 58.9)],
        [(-6.4, 59.8), (2.8, 59.8), (2.3, 60.8), (-6.9, 60.8)],
    ]
    accents = [polygon(points, ROOF-.45, ROOF+.03) for points in grooves]
    for accent in accents:
        lid = lid.cut(accent)
    badge = cq.Workplane('XY', origin=(0, 43.3, ROOF-.38)).transformed(rotate=(0, 0, 90)).text(
        'DS5', 5.0, .44, font='Arial', kind='bold', combine=False).val()
    lid = lid.cut(badge)
    parts = {'top': lid, 'base': bottom, 'pair-button': cap, 'status-lens': lens}
    pcb_parts = dict(zip(('SW1', 'U1', 'LED1', 'USB1', 'PCB'), (switch, radio, led, plug, board)))
    checks = {}
    for name, solid in parts.items():
        assert solid.isValid() and len(solid.Solids()) == 1, (name, solid.isValid(), [(dims(piece), piece.Volume()) for piece in solid.Solids()])
        for ref, other in pcb_parts.items():
            amount = overlap(solid, other)
            checks[f'{name} / {ref}'] = round(amount, 6)
            assert amount < 1e-5, (name, ref, amount)
    for index, (name, solid) in enumerate(parts.items()):
        for other_name, other in list(parts.items())[index+1:]:
            amount = overlap(solid, other)
            checks[f'{name} / {other_name}'] = round(amount, 6)
            assert amount < 1e-5, (name, other_name, amount)

    assembly = cq.Assembly(name='DS5Dongle V1 - Neon Circuit')
    scene = []
    colors = {'top': (.91, .94, .99), 'base': (.065, .082, .15),
              'pair-button': (.11, .13, .22), 'status-lens': (.12, .65, 1.0)}
    for name, solid in parts.items():
        part(colors[name], solid, name, assembly, scene)
        printable = solid
        if name in ('top', 'pair-button', 'status-lens'):
            printable = solid.rotate((0, 0, 0), (1, 0, 0), 180)
        printable = printable.translate((0, 0, -printable.BoundingBox().zmin))
        cq.exporters.export(printable, str(OUTPUT / f'print-{name}.stl'), tolerance=.025, angularTolerance=.12)
    part((.62, .67, .76), plug, 'USB-A plug reference', assembly, scene)
    for col, (name, solid) in zip(((.10,.12,.15),(.19,.23,.28),(.26,.66,.99),(.04,.29,.24)),
                                  [('SW1', switch), ('U1', radio), ('LED1', led), ('PCB', board)]):
        part(col, solid, name, assembly, scene)
    assembly.export(str(OUTPUT / 'DS5Dongle-V1-Neon-Circuit.step'))
    colors = [(.39,.24,.87), (.93,.12,.56), (1.0,.22,.5), (1.0,.36,.43), (1.0,.59,.30)]
    for index, (accent, color) in enumerate(zip(accents, colors)):
        scene.append((f'accent {index}', accent.translate((0, 0, -.39)), color))
    scene.append(('badge paint', badge.translate((0, 0, -.34)), (.08,.10,.20)))
    measurements = dict(pcb={name:dims(solid) for name, solid in pcb_parts.items()},
                        parts={name:dims(solid) for name, solid in parts.items()},
                        intersections_mm3=checks, usb_exposed_mm=round(FRONT-uy0, 3),
                        pair_button_center=[sx, sy], led_center=[lx, ly])
    (OUTPUT / 'fit-check.json').write_text(json.dumps(measurements, indent=2), encoding='utf-8')
    return scene


if __name__ == '__main__':
    scene = build()
    if '--render' in sys.argv:
        from render_shell import render
        render(scene, OUTPUT)
