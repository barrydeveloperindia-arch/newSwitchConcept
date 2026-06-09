import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path

def generate_pdf():
    # 1. Primary Parameters (matching the plate design)
    PLATE_LENGTH = 87.2
    PLATE_WIDTH = 68.2
    PLATE_THICKNESS = 7.2  # Max thickness (Z)
    CORNER_RADIUS = 3.5
    TAPER_SPAN = 10.0      # X-taper span
    EDGE_THICKNESS_Y = 4.3   # Edge thickness top/bottom (Side View)
    EDGE_THICKNESS_X = 4.0   # Edge thickness left/right (Top View)
    
    half_l = PLATE_LENGTH / 2.0
    half_w = PLATE_WIDTH / 2.0
    thick_half = PLATE_THICKNESS / 2.0  # 3.6 mm
    
    # Rectangular Cutout parameters
    CUTOUT_W = 16.0  # updated from 22.5 mm to 16.0 mm
    CUTOUT_H = 32.6
    # Left edge is exactly 56.2 mm from the left borderline (-half_l = -43.6)
    left_x = -half_l + 56.2 # 12.6
    right_x = left_x + CUTOUT_W # 28.6
    # Center X
    cutout_center_x = (right_x + left_x) / 2.0 # 20.6
    # Center Y is 0.0 (since 17.8 mm from top and bottom: 34.1 - 17.8 = 16.3)
    top_y = half_w - 17.8 # 16.3
    bottom_y = -half_w + 17.8 # -16.3
    
    # First Circular Cutout parameters
    hole_r = 3.0  # radius (dia 6.0 mm)
    hole_x = -half_l + 20.5 # -23.1
    hole_y = -half_w + 24.9 # -9.2
    
    # Second Circular Cutout parameters (Adjacent)
    hole2_r = 3.0
    hole2_x = hole_x + 19.5 # -3.6
    hole2_y = hole_y # -9.2
    
    # Side view: front edge is at thick_half - EDGE_THICKNESS_Y = 3.6 - 4.3 = -0.7 mm
    edge_front_x_side = thick_half - EDGE_THICKNESS_Y
    
    # Top view: front edge is at -thick_half + EDGE_THICKNESS_X = -3.6 + 4.0 = 0.4 mm
    edge_front_y_top = -thick_half + EDGE_THICKNESS_X  # 0.4 mm
    
    # Quadratic curve control point coordinate for continuous Y-convexity
    # We solve for X_c so the midpoint of the Bezier curve is at -thick_half (-3.6)
    # Midpoint of Bezier curve = 0.25 * P0 + 0.5 * P1 + 0.25 * P2
    # P0 = (edge_front_x_side, half_w) = (-0.7, 34.1)
    # P2 = (edge_front_x_side, -half_w) = (-0.7, -34.1)
    # Midpoint X = 0.25 * (-0.7 - 0.7) + 0.5 * X_c = -3.6
    # -0.35 + 0.5 * X_c = -3.6 => X_c = -6.5
    control_x = -6.5
    
    r = CORNER_RADIUS
    
    # Define directories
    twod_dir = os.path.dirname(os.path.abspath(__file__))
    pdf_path = os.path.join(twod_dir, "englabs_modular_plate_drawing.pdf")
    
    print(f"Generating blueprint PDF at {pdf_path}...")
    
    # Create figure with standard A4 aspect ratio (landscape)
    fig = plt.figure(figsize=(11.69, 8.27), facecolor='white')
    
    # 2. Main blueprint border
    ax_border = fig.add_axes([0, 0, 1, 1], facecolor='none')
    ax_border.axis('off')
    ax_border.add_patch(patches.Rectangle((0.02, 0.02), 0.96, 0.96, fill=False, edgecolor='black', linewidth=1.5))
    ax_border.add_patch(patches.Rectangle((0.025, 0.025), 0.95, 0.95, fill=False, edgecolor='black', linewidth=0.5))
    
    # 3. Title Block (bottom right)
    ax_border.add_patch(patches.Rectangle((0.65, 0.025), 0.325, 0.155, fill=True, facecolor='#f5f5f5', edgecolor='black', linewidth=1.0))
    ax_border.plot([0.65, 0.975], [0.10, 0.10], color='black', linewidth=0.5)
    ax_border.plot([0.65, 0.975], [0.0625, 0.0625], color='black', linewidth=0.5)
    ax_border.plot([0.81, 0.81], [0.025, 0.10], color='black', linewidth=0.5)
    
    # Add text to title block
    ax_border.text(0.66, 0.15, 'ENGLABS PVT. LTD.', fontsize=12, fontweight='bold', va='center')
    ax_border.text(0.66, 0.12, 'REDESIGN PROJECT: MODULAR PLATE', fontsize=8, va='center')
    ax_border.text(0.66, 0.08, 'PART: BASE PLATE WITH APERTURES', fontsize=10, fontweight='bold', va='center')
    
    ax_border.text(0.66, 0.043, 'DRN BY: Antigravity', fontsize=7, va='center')
    ax_border.text(0.66, 0.032, 'DATE: 2026-06-09', fontsize=7, va='center')
    ax_border.text(0.82, 0.08, 'SCALE: 1:1', fontsize=8, va='center')
    ax_border.text(0.82, 0.043, 'SHEET: 1 OF 1', fontsize=7, va='center')
    ax_border.text(0.82, 0.032, 'REV: 10.0 (16mm Cutout Width)', fontsize=7, va='center')
    
    # 4. Third Angle Projection Symbol
    sym_x = 0.925
    sym_y = 0.14
    ax_border.add_patch(patches.Circle((sym_x, sym_y), 0.008, fill=False, edgecolor='black', linewidth=0.5))
    ax_border.add_patch(patches.Circle((sym_x, sym_y), 0.015, fill=False, edgecolor='black', linewidth=0.5))
    ax_border.plot([sym_x - 0.022, sym_x + 0.032], [sym_y, sym_y], color='grey', linestyle='-.', linewidth=0.5)
    ax_border.plot([sym_x, sym_x], [sym_y - 0.02, sym_y + 0.02], color='grey', linestyle='-.', linewidth=0.5)
    # Cone projection
    cone_pts = [
        [sym_x + 0.012, sym_y - 0.008],
        [sym_x + 0.012, sym_y + 0.008],
        [sym_x + 0.026, sym_y + 0.015],
        [sym_x + 0.026, sym_y - 0.015]
    ]
    ax_border.add_patch(patches.Polygon(cone_pts, fill=False, edgecolor='black', linewidth=0.5))
    
    # 5. Front View (Center-Left)
    ax_front = fig.add_axes([0.08, 0.22, 0.45, 0.55], facecolor='none')
    ax_front.set_xlim(-55, 55)
    ax_front.set_ylim(-45, 45)
    ax_front.set_aspect('equal')
    ax_front.axis('off')
    ax_front.text(0, -42, 'FRONT VIEW', fontsize=10, fontweight='bold', ha='center')
    
    # Draw rounded rectangle plate outline manually
    front_path_data = [
        (Path.MOVETO, (-half_l + r, half_w)),
        (Path.LINETO, (half_l - r, half_w)),
        # Top-right corner arc
        (Path.CURVE3, (half_l, half_w)),
        (Path.LINETO, (half_l, half_w - r)),
        (Path.LINETO, (half_l, -half_w + r)),
        # Bottom-right corner arc
        (Path.CURVE3, (half_l, -half_w)),
        (Path.LINETO, (half_l - r, -half_w)),
        (Path.LINETO, (-half_l + r, -half_w)),
        # Bottom-left corner arc
        (Path.CURVE3, (-half_l, -half_w)),
        (Path.LINETO, (-half_l, -half_w + r)),
        (Path.LINETO, (-half_l, half_w - r)),
        # Top-left corner arc
        (Path.CURVE3, (-half_l, half_w)),
        (Path.LINETO, (-half_l + r, half_w)),
        (Path.CLOSEPOLY, (0, 0))
    ]
    codes, verts = zip(*front_path_data)
    front_path = Path(verts, codes)
    ax_front.add_patch(patches.PathPatch(front_path, fill=False, edgecolor='black', linewidth=1.2))
    
    # Draw Switch Cutout Rectangle (Width = 16.0 mm)
    ax_front.add_patch(patches.Rectangle((left_x, bottom_y), CUTOUT_W, CUTOUT_H, fill=False, edgecolor='black', linewidth=1.2))
    
    # Draw First Circle Cutout
    ax_front.add_patch(patches.Circle((hole_x, hole_y), hole_r, fill=False, edgecolor='black', linewidth=1.2))
    
    # Draw Second Circle Cutout (Adjacent)
    ax_front.add_patch(patches.Circle((hole2_x, hole2_y), hole2_r, fill=False, edgecolor='black', linewidth=1.2))
    
    # Flat Center Face Boundary (dashed vertical lines where X-taper starts)
    flat_l = half_l - TAPER_SPAN
    ax_front.plot([-flat_l, -flat_l], [-half_w, half_w], color='grey', linestyle='--', linewidth=0.6)
    ax_front.plot([flat_l, flat_l], [-half_w, half_w], color='grey', linestyle='--', linewidth=0.6)
    
    # Center lines
    ax_front.plot([-50, 50], [0, 0], color='grey', linestyle='-.', linewidth=0.5)
    ax_front.plot([0, 0], [-40, 40], color='grey', linestyle='-.', linewidth=0.5)
    
    # Front View Dimensions
    # Height dimension (68.2)
    ax_front.annotate('', xy=(-49, -half_w), xytext=(-49, half_w),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([-49, -half_l], [half_w, half_w], color='black', lw=0.5)
    ax_front.plot([-49, -half_l], [-half_w, -half_w], color='black', lw=0.5)
    ax_front.text(-51, 0, f'{PLATE_WIDTH:.1f}', rotation=90, va='center', ha='right', fontsize=8)
    
    # Length dimension (87.2)
    ax_front.annotate('', xy=(-half_l, -39), xytext=(half_l, -39),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([-half_l, -half_l], [-39, -half_w], color='black', lw=0.5)
    ax_front.plot([half_l, half_l], [-39, -half_w], color='black', lw=0.5)
    ax_front.text(0, -41, f'{PLATE_LENGTH:.1f}', va='top', ha='center', fontsize=8)
    
    # Corner radius callout
    ax_front.annotate(f'R{CORNER_RADIUS:.1f}', xy=(half_l - 1.0, half_w - 1.0), xytext=(half_l + 10.0, half_w + 8.0),
                      arrowprops=dict(arrowstyle='->', color='black', lw=0.8), fontsize=8)
    
    # Taper span dimension (10.0)
    ax_front.annotate('', xy=(half_l - TAPER_SPAN, -30), xytext=(half_l, -30),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([half_l - TAPER_SPAN, half_l - TAPER_SPAN], [-32, -28], color='black', lw=0.5)
    ax_front.text(half_l - TAPER_SPAN/2, -28, f'{TAPER_SPAN:.1f}', va='bottom', ha='center', fontsize=7)
    
    # Rectangular Cutout Spacing Dimensions:
    # 56.2 mm horizontal spacing from left borderline to left edge of cutout
    ax_front.annotate('', xy=(-half_l, 22.0), xytext=(left_x, 22.0),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([-half_l, -half_l], [top_y, 24.0], color='black', lw=0.5)
    ax_front.plot([left_x, left_x], [top_y, 24.0], color='black', lw=0.5)
    ax_front.text((-half_l + left_x)/2, 23.0, '56.2', va='bottom', ha='center', fontsize=7)
    
    # 17.8 mm vertical spacing from top
    ax_front.annotate('', xy=(20.0, top_y), xytext=(20.0, half_w),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([left_x, 22.0], [top_y, top_y], color='black', lw=0.5)
    ax_front.text(18.0, (top_y + half_w)/2, '17.8', va='center', ha='right', fontsize=7)
    
    # Cutout Width dimension (16.0)
    ax_front.annotate('', xy=(left_x, -22.0), xytext=(right_x, -22.0),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([left_x, left_x], [bottom_y, -24.0], color='black', lw=0.5)
    ax_front.plot([right_x, right_x], [bottom_y, -24.0], color='black', lw=0.5)
    ax_front.text(cutout_center_x, -21.0, f'{CUTOUT_W:.1f}', va='bottom', ha='center', fontsize=7)
    
    # Cutout Height dimension (32.6)
    ax_front.annotate('', xy=(2.0, bottom_y), xytext=(2.0, top_y),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([2.0, left_x], [top_y, top_y], color='black', lw=0.5)
    ax_front.plot([2.0, left_x], [bottom_y, bottom_y], color='black', lw=0.5)
    ax_front.text(0.0, 0.0, f'{CUTOUT_H:.1f}', va='center', ha='right', fontsize=7)
    
    # Circular Cutout Dimensions:
    # 20.5 mm spacing from left borderline to first circle center
    ax_front.annotate('', xy=(-half_l, -28.0), xytext=(hole_x, -28.0),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([-half_l, -half_l], [bottom_y, -30.0], color='black', lw=0.5)
    ax_front.plot([hole_x, hole_x], [hole_y, -30.0], color='black', lw=0.5)
    ax_front.text((-half_l + hole_x)/2, -27.0, '20.5', va='bottom', ha='center', fontsize=7)
    
    # 24.9 mm spacing from bottom borderline to first circle center
    ax_front.annotate('', xy=(-38.0, -half_w), xytext=(-38.0, hole_y),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([-half_l, -36.0], [hole_y, hole_y], color='black', lw=0.5)
    ax_front.text(-36.0, (-half_w + hole_y)/2, '24.9', va='center', ha='left', fontsize=7)
    
    # 19.5 mm spacing between circular hole centers
    ax_front.annotate('', xy=(hole_x, -18.0), xytext=(hole2_x, -18.0),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_front.plot([hole_x, hole_x], [hole_y, -20.0], color='black', lw=0.5)
    ax_front.plot([hole2_x, hole2_x], [hole2_y, -20.0], color='black', lw=0.5)
    ax_front.text((hole_x + hole2_x)/2, -17.0, '19.5', va='bottom', ha='center', fontsize=7)
    
    # Diameter callout (Ø6.0) for the holes
    ax_front.annotate('2x Ø6.0', xy=(hole_x - 1.5, hole_y + 1.5), xytext=(hole_x - 10.0, hole_y + 10.0),
                      arrowprops=dict(arrowstyle='->', color='black', lw=0.8), fontsize=8)
    
    
    # 6. Side View (Right Side)
    ax_side = fig.add_axes([0.62, 0.22, 0.28, 0.55], facecolor='none')
    ax_side.set_xlim(-8, 12)
    ax_side.set_ylim(-45, 45)
    ax_side.set_aspect('equal')
    ax_side.axis('off')
    ax_side.text(2, -42, 'SIDE VIEW', fontsize=10, fontweight='bold', ha='center')
    
    # Side View Profile: Continuous convex front curve (on the left)
    # Peak is at -thick_half (-3.6) at Y = 0.
    # Edges are at edge_front_x_side (-0.7) at Y = +/- half_w.
    # Back face is flat at thick_half (3.6).
    side_path_data = [
        (Path.MOVETO, (thick_half, -half_w)),
        (Path.LINETO, (thick_half, half_w)),
        (Path.LINETO, (edge_front_x_side, half_w)),
        # Continuous convex arc top-to-bottom
        (Path.CURVE3, (control_x, 0.0)),
        (Path.CURVE3, (edge_front_x_side, -half_w)),
        (Path.LINETO, (thick_half, -half_w)),
        (Path.CLOSEPOLY, (thick_half, -half_w))
    ]
    s_codes, s_verts = zip(*side_path_data)
    side_path = Path(s_verts, s_codes)
    ax_side.add_patch(patches.PathPatch(side_path, fill=False, edgecolor='black', linewidth=1.2))
    
    # Hidden detail lines for Switch Cutout through-hole in Side View
    ax_side.plot([-2.9, thick_half], [top_y, top_y], color='black', linestyle='--', linewidth=0.8)
    ax_side.plot([-2.9, thick_half], [bottom_y, bottom_y], color='black', linestyle='--', linewidth=0.8)
    
    # Hidden detail lines for Circular Cutouts through-hole in Side View (both are aligned at Y = -9.2 mm)
    ax_side.plot([-3.4, thick_half], [hole_y - hole_r, hole_y - hole_r], color='black', linestyle='--', linewidth=0.8)
    ax_side.plot([-3.4, thick_half], [hole_y + hole_r, hole_y + hole_r], color='black', linestyle='--', linewidth=0.8)
    
    # Horizontal center line
    ax_side.plot([-8, 8], [0, 0], color='grey', linestyle='-.', linewidth=0.5)
    # Projection lines from Front View
    ax_side.plot([-8, edge_front_x_side], [half_w, half_w], color='grey', linestyle=':', linewidth=0.5)
    ax_side.plot([-8, edge_front_x_side], [-half_w, -half_w], color='grey', linestyle=':', linewidth=0.5)
    
    # Side View Dimensions
    # Thickness dimension (7.2)
    ax_side.annotate('', xy=(-thick_half, -39), xytext=(thick_half, -39),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_side.plot([-thick_half, -thick_half], [-39, 0.0], color='black', lw=0.5)
    ax_side.plot([thick_half, thick_half], [-39, -half_w], color='black', lw=0.5)
    ax_side.text(0, -41, f'{PLATE_THICKNESS:.1f}', va='top', ha='center', fontsize=8)
    
    # Edge thickness dimension (4.3)
    ax_side.annotate('', xy=(edge_front_x_side, 38), xytext=(thick_half, 38),
                      arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_side.plot([edge_front_x_side, edge_front_x_side], [half_w, 39], color='black', lw=0.5)
    ax_side.plot([thick_half, thick_half], [half_w, 39], color='black', lw=0.5)
    ax_side.text((edge_front_x_side + thick_half)/2, 40, f'{EDGE_THICKNESS_Y:.1f}', va='bottom', ha='center', fontsize=7)
    
    
    # 7. Top View (Above Front View)
    ax_top = fig.add_axes([0.08, 0.80, 0.45, 0.12], facecolor='none')
    ax_top.set_xlim(-55, 55)
    ax_top.set_ylim(-8, 12)
    ax_top.set_aspect('equal')
    ax_top.axis('off')
    ax_top.text(0, 10, 'TOP VIEW', fontsize=10, fontweight='bold', ha='center')
    
    # Top View Profile: Flat back at the top (Y = thick_half = 3.6),
    # Front face has a flat center section of width flat_l*2 at Y = -thick_half (-3.6).
    # Curves down to edge thickness (Y = -edge_front_y_top = 0.4) at the outer edges (X = +/- half_l).
    top_path_data = [
        (Path.MOVETO, (-half_l, thick_half)),
        (Path.LINETO, (half_l, thick_half)),
        (Path.LINETO, (half_l, edge_front_y_top)),
        # Right taper curve (convex, G1 tangent at flat start)
        (Path.CURVE3, (half_l, -thick_half)),
        (Path.CURVE3, (flat_l, -thick_half)),
        # Flat center face
        (Path.LINETO, (-flat_l, -thick_half)),
        # Left taper curve (convex, G1 tangent at flat start)
        (Path.CURVE3, (-half_l, -thick_half)),
        (Path.CURVE3, (-half_l, edge_front_y_top)),
        (Path.LINETO, (-half_l, thick_half)),
        (Path.CLOSEPOLY, (-half_l, thick_half))
    ]
    t_codes, t_verts = zip(*top_path_data)
    top_path = Path(t_verts, t_codes)
    ax_top.add_patch(patches.PathPatch(top_path, fill=False, edgecolor='black', linewidth=1.2))
    
    # Hidden detail lines for Switch Cutout through-hole in Top View
    # Plotted vertically from back face (3.6) to front face (-3.6) at X = left_x (12.6) and right_x (28.6)
    ax_top.plot([left_x, left_x], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    ax_top.plot([right_x, right_x], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    
    # Hidden detail lines for First Circular Cutout through-hole in Top View
    ax_top.plot([hole_x - hole_r, hole_x - hole_r], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    ax_top.plot([hole_x + hole_r, hole_x + hole_r], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    
    # Hidden detail lines for Second Circular Cutout through-hole in Top View
    ax_top.plot([hole2_x - hole2_r, hole2_x - hole2_r], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    ax_top.plot([hole2_x + hole2_r, hole2_x + hole2_r], [-thick_half, thick_half], color='black', linestyle='--', linewidth=0.8)
    
    # Vertical center line
    ax_top.plot([0, 0], [-8, 8], color='grey', linestyle='-.', linewidth=0.5)
    # Projection lines from Front View
    ax_top.plot([-half_l, -half_l], [-5, -thick_half], color='grey', linestyle=':', linewidth=0.5)
    ax_top.plot([half_l, half_l], [-5, -thick_half], color='grey', linestyle=':', linewidth=0.5)
    
    # Edge thickness dimension in Top View (4.0)
    ax_top.plot([half_l, half_l + 3], [edge_front_y_top, edge_front_y_top], color='black', lw=0.5)
    ax_top.plot([half_l, half_l + 3], [thick_half, thick_half], color='black', lw=0.5)
    ax_top.annotate('', xy=(half_l + 2.0, edge_front_y_top), xytext=(half_l + 2.0, thick_half),
                    arrowprops=dict(arrowstyle='<->', color='black', lw=0.8))
    ax_top.text(half_l + 3.5, (thick_half + edge_front_y_top)/2, f'{EDGE_THICKNESS_X:.1f}', va='center', ha='left', fontsize=7)
    
    # Save file
    plt.savefig(pdf_path, format='pdf', dpi=300)
    plt.close()
    print("PDF saved successfully.")

if __name__ == "__main__":
    generate_pdf()
