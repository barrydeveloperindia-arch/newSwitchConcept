import os
import cadquery as cq

print("Building final plate geometry for SVG export...")
plate = cq.Workplane("XY").box(146.0, 86.0, 10.0)
plate = plate.edges("|Z").fillet(3.5)

top_cut = (
    cq.Workplane("ZY")
    .moveTo(5.0, 33.0)
    .threePointArc((3.5, 38.0), (0.0, 43.0))
    .lineTo(0.0, 45.0)
    .lineTo(6.0, 45.0)
    .lineTo(6.0, 33.0)
    .close()
)
bottom_cut = (
    cq.Workplane("ZY")
    .moveTo(5.0, -33.0)
    .threePointArc((3.5, -38.0), (0.0, -43.0))
    .lineTo(0.0, -45.0)
    .lineTo(6.0, -45.0)
    .lineTo(6.0, -33.0)
    .close()
)
plate = plate.cut(top_cut.extrude(150.0, both=True))
plate = plate.cut(bottom_cut.extrude(150.0, both=True))

right_cut = (
    cq.Workplane("ZX")
    .moveTo(63.0, 5.0)
    .threePointArc((68.0, 3.5), (73.0, 0.0))
    .lineTo(75.0, 0.0)
    .lineTo(75.0, 6.0)
    .lineTo(63.0, 6.0)
    .close()
)
left_cut = (
    cq.Workplane("ZX")
    .moveTo(-63.0, 5.0)
    .threePointArc((-68.0, 3.5), (-73.0, 0.0))
    .lineTo(-75.0, 0.0)
    .lineTo(-75.0, 6.0)
    .lineTo(-63.0, 6.0)
    .close()
)
plate = plate.cut(right_cut.extrude(100.0, both=True))
plate = plate.cut(left_cut.extrude(100.0, both=True))
plate = plate.faces(">Z").edges().fillet(0.5)

for x in [-60.5, 60.5]:
    cbore = cq.Workplane("XY").workplane(offset=2.5).center(x, 0.0).circle(4.0).extrude(2.6)
    thru = cq.Workplane("XY").workplane(offset=-6.0).center(x, 0.0).circle(1.75).extrude(12.0)
    plate = plate.cut(cbore).cut(thru)

bezel = cq.Workplane("XY").workplane(offset=5.0).center(-16.75, 0.0).circle(25.75).extrude(0.5)
pocket = cq.Workplane("XY").workplane(offset=5.0).center(-16.75, 0.0).circle(19.0).extrude(0.6)
bezel = bezel.cut(pocket)
bezel = bezel.faces(">Z").edges().fillet(0.3)

plate = plate.union(bezel)

earth_slot = (
    cq.Workplane("XY").workplane(offset=-6.0)
    .center(-16.75, 9.0).circle(3.25).extrude(12.0)
    .union(
        cq.Workplane("XY").workplane(offset=-6.0)
        .center(-16.75, 13.0).circle(4.1).extrude(12.0)
    )
)

neutral_slot = (
    cq.Workplane("XY").workplane(offset=-6.0)
    .center(-16.75 - 9.55, -9.55).circle(2.75).extrude(12.0)
    .union(
        cq.Workplane("XY").workplane(offset=-6.0)
        .center(-16.75 - 12.70, -12.70).circle(3.75).extrude(12.0)
    )
    .union(
        cq.Workplane("XY").workplane(offset=-6.0)
        .center(-16.75 - 11.125, -11.125).circle(2.75).extrude(12.0)
    )
)

live_slot = (
    cq.Workplane("XY").workplane(offset=-6.0)
    .center(-16.75 + 9.55, -9.55).circle(2.75).extrude(12.0)
    .union(
        cq.Workplane("XY").workplane(offset=-6.0)
        .center(-16.75 + 12.70, -12.70).circle(3.75).extrude(12.0)
    )
    .union(
        cq.Workplane("XY").workplane(offset=-6.0)
        .center(-16.75 + 11.125, -11.125).circle(2.75).extrude(12.0)
    )
)

plate = plate.cut(earth_slot).cut(neutral_slot).cut(live_slot)

switch_cutout = cq.Workplane("XY").workplane(offset=-6.0).center(33.5, 0.0).box(22.5, 76.0, 12.0, centered=(True, True, False))
plate = plate.cut(switch_cutout)

rocker = cq.Workplane("XY").workplane(offset=-5.0).center(33.5, 0.0).box(18.0, 72.0, 10.0, centered=(True, True, False))
rocker = rocker.edges("|Z").fillet(1.0)
rocker = rocker.faces(">Z").edges().fillet(0.5)

mockup = plate.union(rocker)

# Export options for SVG
opts = {
    'width': 1000,
    'height': 1000,
    'marginLeft': 80,
    'marginTop': 80,
    'projectionDir': (1, -1.2, 1.2),
    'strokeWidth': 1.5,
    'strokeColor': (30, 30, 30),
    'showHidden': False,
    'showAxes': False
}

print("Generating SVG content...")
svg_text = cq.exporters.getSVG(mockup.val(), opts)

# Wrap it in HTML with a premium CAD viewport style
html_content = f"""
<!DOCTYPE html>
<html>
<head>
<style>
body {{
    background-color: #1e1e24;
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
    margin: 0;
    overflow: hidden;
}}
svg {{
    background-color: #1e1e24;
    filter: drop-shadow(0px 10px 30px rgba(0,0,0,0.6));
}}
path {{
    stroke: #b0c4de !important; /* light steel blue */
}}
</style>
</head>
<body>
{svg_text}
</body>
</html>
"""

workspace_dir = os.path.dirname(os.path.abspath(__file__))
html_path = os.path.join(workspace_dir, "englabs_modular_plate_mockup.html")

with open(html_path, "w") as f:
    f.write(html_content)

print(f"HTML successfully generated at: {html_path}")
