import os
import cadquery as cq

def generate_plate():
    # 1. Design Parameters (Parametric dimensions)
    PLATE_LENGTH = 87.2      # Horizontal dimension (X-axis)
    PLATE_WIDTH = 68.2       # Vertical dimension (Y-axis)
    PLATE_THICKNESS = 10.0   # Initial box thickness (Z-axis is cut down to 7.2 mm max)
    CORNER_RADIUS = 3.5      # Corner fillet radius
    TAPER_SPAN_X = 10.0      # Width of the curved profile in X-direction
    
    half_l = PLATE_LENGTH / 2.0
    half_w = PLATE_WIDTH / 2.0
    thick_half = PLATE_THICKNESS / 2.0
    
    # Target values:
    # Max thickness at center = 7.2 mm (Z = -5.0 + 7.2 = 2.2 mm)
    # Side View Y-edge thickness = 4.3 mm (Z = -5.0 + 4.3 = -0.7 mm at Y = 34.1 mm)
    # Top View X-edge thickness = 4.0 mm (Z = -5.0 + 4.0 = -1.0 mm at X = 43.6 mm)
    peak_z = 2.2
    edge_z_y = -0.7
    edge_z_x = -1.0
    mid_z_y = 1.48           # Mathematically derived circular arc midpoint Z at Y = 17.05 mm
    mid_z_x = 1.46           # Mathematically derived circular arc midpoint Z at X = 38.6 mm
    
    print(f"Building base plate geometry with dimensions {PLATE_LENGTH} mm x {PLATE_WIDTH} mm...")
    plate = cq.Workplane("XY").box(PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
    
    # Fillet vertical corners (parallel to Z)
    plate = plate.edges("|Z").fillet(CORNER_RADIUS)
    
    # Curved top and bottom profile cutting tools (continuous arc from center Y=0 to Y=half_w)
    top_cut = (
        cq.Workplane("ZY")
        .moveTo(peak_z, 0.0)
        .threePointArc((mid_z_y, half_w / 2.0), (edge_z_y, half_w))
        .lineTo(edge_z_y, half_w + 2.0)
        .lineTo(thick_half + 1.0, half_w + 2.0)
        .lineTo(thick_half + 1.0, 0.0)
        .close()
    )
    bottom_cut = (
        cq.Workplane("ZY")
        .moveTo(peak_z, 0.0)
        .threePointArc((mid_z_y, -half_w / 2.0), (edge_z_y, -half_w))
        .lineTo(edge_z_y, -(half_w + 2.0))
        .lineTo(thick_half + 1.0, -(half_w + 2.0))
        .lineTo(thick_half + 1.0, 0.0)
        .close()
    )
    plate = plate.cut(top_cut.extrude(PLATE_LENGTH + 20.0, both=True))
    plate = plate.cut(bottom_cut.extrude(PLATE_LENGTH + 20.0, both=True))
    
    # Curved left and right profile cutting tools (along X edges in ZX plane)
    right_cut = (
        cq.Workplane("ZX")
        .moveTo(half_l - TAPER_SPAN_X, peak_z)
        .threePointArc((half_l - TAPER_SPAN_X/2.0, mid_z_x), (half_l, edge_z_x))
        .lineTo(half_l + 2.0, edge_z_x)
        .lineTo(half_l + 2.0, thick_half + 1.0)
        .lineTo(half_l - TAPER_SPAN_X, thick_half + 1.0)
        .close()
    )
    left_cut = (
        cq.Workplane("ZX")
        .moveTo(-(half_l - TAPER_SPAN_X), peak_z)
        .threePointArc((-(half_l - TAPER_SPAN_X/2.0), mid_z_x), (-half_l, edge_z_x))
        .lineTo(-(half_l + 2.0), edge_z_x)
        .lineTo(-(half_l + 2.0), thick_half + 1.0)
        .lineTo(-(half_l - TAPER_SPAN_X), thick_half + 1.0)
        .close()
    )
    plate = plate.cut(right_cut.extrude(PLATE_WIDTH + 20.0, both=True))
    plate = plate.cut(left_cut.extrude(PLATE_WIDTH + 20.0, both=True))
    
    # Fillet front face edges (the face with maximum Z) with 0.5 mm radius
    plate = plate.faces(">Z").edges().fillet(0.5)
    
    # 3. Rectangular Switch Cutout on the Right Side
    # Width = 16.0 mm (updated from 22.5 mm)
    # Height = 32.6 mm (68.2 - 2 * 17.8)
    # Centered in Y, Left edge is 56.2 mm away from left borderline (-43.6 mm)
    # Center X = -43.6 + 56.2 + 16.0/2.0 = 20.6 mm
    cutout_w = 16.0
    cutout_h = 32.6
    center_x = -half_l + 56.2 + cutout_w / 2.0
    
    print(f"Cutting rectangular switch box at X={center_x:.2f} mm...")
    switch_cut = cq.Workplane("XY").workplane(offset=-6.0).center(center_x, 0.0).box(cutout_w, cutout_h, 12.0, centered=(True, True, False))
    plate = plate.cut(switch_cut)
    
    # 4. Circular Cutout on the Left Side
    # Diameter = 6.0 mm (radius = 3.0 mm)
    # Left edge of plate is at -43.6 mm, so center X = -43.6 + 20.5 = -23.1 mm
    # Bottom edge of plate is at -34.1 mm, so center Y = -34.1 + 24.9 = -9.2 mm
    hole_r = 3.0
    hole_x = -half_l + 20.5
    hole_y = -half_w + 24.9
    
    print(f"Cutting circular hole at X={hole_x:.2f}, Y={hole_y:.2f} mm...")
    circle_cut = cq.Workplane("XY").workplane(offset=-6.0).center(hole_x, hole_y).circle(hole_r).extrude(12.0)
    plate = plate.cut(circle_cut)
    
    # 5. Second Circular Cutout on the Left Side (Adjacent)
    # Diameter = 6.0 mm (radius = 3.0 mm)
    # Center distance = 19.5 mm to the right of the first hole (-23.1 mm)
    # Center X = -23.1 + 19.5 = -3.6 mm
    # Center Y = -9.2 mm
    hole2_r = 3.0
    hole2_x = hole_x + 19.5
    hole2_y = hole_y
    
    print(f"Cutting second circular hole at X={hole2_x:.2f}, Y={hole2_y:.2f} mm...")
    circle2_cut = cq.Workplane("XY").workplane(offset=-6.0).center(hole2_x, hole2_y).circle(hole2_r).extrude(12.0)
    plate = plate.cut(circle2_cut)
    
    # Define directories
    cad_dir = os.path.dirname(os.path.abspath(__file__))
    workspace_dir = os.path.dirname(cad_dir)
    twod_dir = os.path.join(workspace_dir, "2D")
    
    os.makedirs(cad_dir, exist_ok=True)
    os.makedirs(twod_dir, exist_ok=True)
    
    # 6. Create Flat Rocker Switch Button (Z from -5.0 to 2.2)
    print("Building rocker switch button geometry...")
    switch = (
        cq.Workplane("XY")
        .workplane(offset=-5.0)
        .center(center_x, 0.0)
        .box(14.0, 30.6, 7.2, centered=(True, True, False))
    )
    switch = switch.edges("|Z").fillet(0.5)
    switch = switch.faces(">Z").edges().fillet(0.3)
    
    # 7. Create Connecting Base (fuses switch to plate, leaving a 1.0mm wide, 1.5mm deep groove)
    print("Building connecting base geometry...")
    connecting_base = (
        cq.Workplane("XY")
        .workplane(offset=-5.0)
        .center(center_x, 0.0)
        .box(16.0, 32.6, 5.7, centered=(True, True, False))
    )
    
    # 8. Create Unified Mockup (One Piece 3D Printable Model)
    print("Creating unified one-piece mockup Solid...")
    mockup = plate.union(connecting_base).union(switch)
    
    paths = {
        "frame_step": os.path.join(cad_dir, "englabs_modular_plate_frame.step"),
        "frame_stl": os.path.join(cad_dir, "englabs_modular_plate_frame.stl"),
        "switch_step": os.path.join(cad_dir, "englabs_modular_plate_switch.step"),
        "switch_stl": os.path.join(cad_dir, "englabs_modular_plate_switch.stl"),
        "mockup_step": os.path.join(cad_dir, "englabs_modular_plate_mockup.step"),
        "mockup_stl": os.path.join(cad_dir, "englabs_modular_plate_mockup.stl")
    }
    
    print("Exporting CAD solid models...")
    # Export Frame
    cq.exporters.export(plate, paths["frame_step"])
    cq.exporters.export(plate, paths["frame_stl"], tolerance=0.005, angularTolerance=0.05)
    
    # Export Switch Rocker
    cq.exporters.export(switch, paths["switch_step"])
    cq.exporters.export(switch, paths["switch_stl"], tolerance=0.005, angularTolerance=0.05)
    
    # Export Unified Mockup (One Piece 3D Printable File)
    cq.exporters.export(mockup, paths["mockup_step"])
    cq.exporters.export(mockup, paths["mockup_stl"], tolerance=0.005, angularTolerance=0.05)
    
    # Generate clean 2D drawing (SVG representation from Mockup)
    opts = {
        'width': 800,
        'height': 600,
        'marginLeft': 60,
        'marginTop': 60,
        'projectionDir': (1, -1.2, 1.2),
        'strokeWidth': 1.5,
        'strokeColor': (30, 30, 30),
        'showHidden': False,
        'showAxes': False
    }
    print("Generating 2D SVG vector lines from mockup...")
    svg_text = cq.exporters.getSVG(mockup.val(), opts)
    
    # Save the SVG drawing file to the 2D folder
    svg_path = os.path.join(twod_dir, "englabs_modular_plate_frame.svg")
    with open(svg_path, "w") as f:
        f.write(svg_text)
        
    # Also generate a temporary HTML page to render it beautifully for screenshot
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
    html_path = os.path.join(twod_dir, "englabs_modular_plate_frame.html")
    with open(html_path, "w") as f:
        f.write(html_content)
        
    print("[SUCCESS] All CAD models (frame, switch, mockup) and 2D drawing successfully generated in respective folders.")

if __name__ == "__main__":
    generate_plate()
