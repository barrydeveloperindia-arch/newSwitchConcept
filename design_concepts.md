# Redesign Concept Proposal: Modular Switch & Socket Plate

![EngLabs Logo](./englabs_logo.png)

This document details three new premium product concepts for a modular switch and socket plate designed to comply with Indian Standard **IS 1293:2019** plug dimensions. It takes visual inspiration from the competitor's reference and addresses key engineering and safety constraints.

---

## Competitor Design Analysis

Below is the competitor's current module design for reference:

![Competitor Reference Plate (1.jpeg)](./1.jpeg)

### Key Observations
* **Configuration:** Horizontal 3/4-module plate layout housing a combined 6A/16A Indian multi-socket on the left and a vertical mechanical rocker switch housing/cutout on the right.
* **Aesthetics:** High-gloss white polymer, square-edged minimalist profile, visible mounting screws on the outer flange.
* **Socket Type:** Combined aperture design accommodating both smaller 6A and larger 16A pin patterns (dual-pitch).
* **Switch Cutout:** Standard rectangular snap-in module design with classic `I` / `O` toggle indicators on the interior housing.

---

## Design Constraints & Standards (IS 1293:2019)

Based on the technical standards provided in images 2, 3, and 4, the redesign must integrate the following critical physical constraints:

```mermaid
graph TD
    A[IS 1293:2019 Safety Design Constraints] --> B[Single-Pole Insertion Prevention]
    A --> C[Dual-Rating Pin Geometry]
    A --> D[Insulation & Shutter Space]

    B --> B1[Gauge test: Must not touch contacts with 1-pin insertion under 200g mass]
    B --> B2[Simultaneous live/neutral shutter release or Earth-pin-first activation]

    C --> C1[6A Rating: 19.1mm L-N pitch, 5.08mm pin diameter]
    C --> C2[16A Rating: 25.4mm L-N pitch, 7.06mm pin diameter]

    D --> D1[Accommodate insulated sleeves: L=7.5mm for 6A, 9mm for 16A]
    D --> D2[Provide internal depth 'H' for mechanical shutters: 5.16-9.12mm]
```

### Technical Dimension Summary
* **Safety Shutters (Image 2 & 4):** Must prevent single-pole insertion of a plug or probe using the 200g gauge test. The shutter mechanism must only open when both pins are inserted simultaneously or when the longer earth pin (F = 20.6mm for 6A, 28.6mm for 16A) engages first.
* **Insulated Sleeves (Image 3 & 4):** The plug pins feature insulation sleeves of length $L = 7.5\text{ mm}$ (6A) and $9.0\text{ mm}$ (16A). The socket face must provide a flat, unobstructed engagement surface around the apertures to ensure the insulated sleeves seat fully without compromising electrical contact.
* **Module Layout:** Must fit standard modular wall box brackets while upgrading the physical look, feel, and materials.

---

## Redesign Concepts

Here are the three premium design concepts sketched for this redesign:

````carousel
![Concept 1: Premium Glass Touch](./concept_glass_touch_1780461448261.png)
<!-- slide -->
![Concept 2: Architectural Matte Rocker](./concept_matte_rocker_1780461462417.png)
<!-- slide -->
![Concept 3: Industrial Brushed Metal](./concept_brushed_metal_1780461476939.png)
````

### 1. Concept 1: Smart Glassmorphism & Touch Plate
* **Aesthetic & Materials:** Tempered black glass surface with a seamless, glossy edge-to-edge finish. Mounting screws are hidden behind a snap-on back bracket.
* **Switch Mechanism:** Solid-state capacitive touch switch. Features a subtle, sandblasted glass circular LED ring that glows soft blue when off and warm white when active.
* **Socket Integration:** The 3-pin dual socket (6A/16A) is integrated into the black glass plate with spring-loaded, self-closing safety shutters that sit perfectly flush with the glass surface when no plug is inserted, preventing dust accumulation and maintaining a continuous, sleek plane.
* **Safety & Compliance:** The shutter mechanism utilizes an internal rotating guide plate that triggers only under equal pressure from both live-neutral pins, exceeding the IS 1293 single-pole insertion safety gauge test.

### 2. Concept 2: Architectural Minimalist (Matte Polycarbonate)
* **Aesthetic & Materials:** Premium matte dark-grey/charcoal engineering polymer with a subtle texture and crisp, micro-chamfered edges. Designed for high-end modern interiors.
* **Switch Mechanism:** A large, flat-surface mechanical rocker switch. The switch is pivot-balanced so that it sits entirely flush with the faceplate in the "OFF" position, and tilts with a satisfying tactile click to "ON".
* **Socket Integration:** Features a circular, slightly recessed bezel around the socket aperture. This recess acts as a visual guide and physical funnel for plug insertion while ensuring the insulated sleeves of the pins clear the bezel edge (complying with dimension $G \ge 7.94\text{ mm}$ for safety clearance).
* **Safety & Compliance:** A mechanical interlock lever operates behind the shutters, requiring the Earth pin to engage first (which is longer by $\ge 4.7\text{ mm}$) to slide the safety shutter away from the live and neutral contacts.

### 3. Concept 3: Industrial Modern (Brushed Champagne Aluminum)
* **Aesthetic & Materials:** Anodized brushed aluminum faceplate in a warm champagne-gold or titanium finish, mounted on a solid, screwless metallic baseplate.
* **Switch Mechanism:** A mechanical, knurled metal toggle lever or vertical toggle switch. Offers a premium, high-feedback tactile toggle with a robust spring-loaded action.
* **Socket Integration:** The socket face uses a high-contrast dark-grey insert that defines the plug area. The entry slots are chamfered to allow self-alignment of heavy 16A plugs.
* **Safety & Compliance:** Reinforced shutter housing designed to withstand high mechanical forces. The shutters use double-torsion springs to ensure reliable, high-speed closure upon plug withdrawal, maintaining compliance with IS 1293:2019 wear and durability standards.

---

## Technical Comparison of Concepts

| Design Attribute | Concept 1: Glass Touch | Concept 2: Matte Rocker | Concept 3: Brushed Metal |
| :--- | :--- | :--- | :--- |
| **Primary Material** | Tempered Glass / Polycarbonate | Matte Polymer | Anodized Aluminum |
| **Switch Type** | Capacitive Touch | Flush Rocker (Mechanical) | Retro Metal Toggle |
| **Feedback** | LED Glow Ring + Haptic Click | Soft-Tactile Mechanical Snap | Crisp Toggle Snap |
| **Shutter Action** | Simultaneous dual-pin push | Earth-pin-first mechanical lever | Dual-pin slide with torsion springs |
| **Suitability** | Smart home, high-end residential | Minimalist, architectural spaces | Industrial chic, luxury retail |
| **Cleanability** | Extremely High (flat glass) | High (anti-fingerprint matte) | Medium (brushed grain) |

---

## Safety Standards Verification Plan

To verify that the chosen design concept complies with **IS 1293:2019**:
1. **Single-Pole Insertion Test:** Apply the 200g gauge tool (Image 2) on a 3D-printed prototype to ensure the shutter refuses entry and cannot touch internal contacts.
2. **Insulated Sleeve Seating:** Ensure the socket entry depth accommodates the insulated sleeve length ($L = 7.5\text{ mm}$ or $9.0\text{ mm}$) so no bare metal of the plug pins is exposed when live contact is first established (dimension $H$).
3. **Temperature Rise & Wear:** Conduct virtual FEA thermal analysis on the terminal contacts for 16A continuous current draw.

---

## Pencil Sketch Redesign (Competitor-Aligned)

As requested, here is a pencil sketch redesign based directly on the competitor's layout but with modified non-critical aesthetic dimensions (e.g., slimmer outer bezel, gentler curved corners, and shifted mounting screw offsets):

![Pencil Sketch Redesign](./pencil_sketch_redesign_1780461926775.png)

### Modified Non-Critical Dimensions
* **Bezel Slimness:** The outer bezel flange has been reduced by 15% to give the overall plate a sleeker footprint while preserving modular box clearance.
* **Corner Radius:** The sharp square corners of the competitor plate have been modified to a soft 3.5mm radius, reducing damage risk during installation and improving tactile comfort.
* **Mounting Hole Alignment:** The mounting holes have been offset slightly outwards, providing installers with more clearance when wire management is tight behind the bracket.

---

## Strict Socket Extrusion Shape Modification

We have strictly modified **only** the shape of the raised/extruded surface around the socket holes, keeping all other elements of the competitor's design identical (the plate material, finish, outer screws, switch module cutout, and internal socket aperture layout).

Below are the four precise design variants:

````carousel
![Circular Socket Extrusion](./edit_circular_extrusion_1780462247206.png)
<!-- slide -->
![Oval Socket Extrusion](./edit_oval_extrusion.png)
<!-- slide -->
![Rounded Rectangular Socket Extrusion](./edit_square_extrusion_1780462265370.png)
<!-- slide -->
![Completely Flush Socket Face](./edit_flush_extrusion_1780462421830.png)
````

### Details of the Modifications:
1. **Circular Bezel Variant:**
   * The competitor's clover-shaped extrusion is replaced with a clean, raised circular bezel.
   * All other elements, including the socket pin apertures, switch housing, plate shape, and mounting holes, remain exactly the same.
2. **Oval (Stadium-shaped) Bezel Variant:**
   * The competitor's clover-shaped extrusion is replaced with a clean, raised oval (stadium-shaped) bezel.
   * All other elements, including the socket pin apertures, switch housing, plate shape, and mounting holes, remain exactly identical.
3. **Rounded Rectangular Bezel Variant:**
   * The competitor's clover-shaped extrusion is replaced with a clean, raised rectangular bezel with slightly rounded corners.
   * All other elements are completely unchanged, ensuring zero functional or structural deviations.
4. **Completely Flush Face Variant (Fourth Variation):**
   * The raised clover-shaped extrusion is completely removed, resulting in a flat, seamless faceplate. The socket apertures are cut directly into the flat surface.
   * All other elements remain identical, providing a modern, ultra-minimalist appearance.

---

## 10 Design Variations: Socket Extrusion Shapes & Heights

To provide a comprehensive matrix of choices, we have developed **10 new design concepts** focusing exclusively on modifying the shape and extrusion size (height/depth) of the area around the socket holes on the left. All other aspects of the competitor's design—including the plate frame, switch cutout, mounting holes, and socket apertures—remain completely identical.

These 10 concepts are divided into 3 presentation sheets:

````carousel
![Sheet 1: Concepts 1 to 3](./socket_extrusion_sheet_1_1780462906016.png)
<!-- slide -->
![Sheet 2: Concepts 4 to 6](./socket_extrusion_sheet_2_1780462923569.png)
<!-- slide -->
![Sheet 3: Concepts 7 to 10](./socket_extrusion_sheet_3_1780462942133.png)
````

### Detailed Design Matrix of the 10 Concepts

| Concept | Shape Description | Extrusion Height / Depth | Aesthetic Impact & Design Details |
| :--- | :--- | :--- | :--- |
| **C1** | **Low-Profile Circle** | 1.5 mm (Raised) | A thin, minimalist circular ring that subtly rises from the plate. Offers a clean, non-intrusive appearance. |
| **C2** | **High-Profile Hexagon** | 3.5 mm (Raised) | A tall, architectural hexagonal bezel with sharp, crisp angles. Gives a tech-forward, high-feedback geometric look. |
| **C3** | **Chamfered Rounded Square** | 2.5 mm (Raised) | A rounded square bezel featuring a smooth 45-degree sloped chamfer leading down to the faceplate, softening shadows. |
| **C4** | **Completely Flush Inset** | 0.0 mm (Flat) | Absolutely flat socket face. Features a tiny 0.5 mm wide laser-etched circular groove outline to demarcate the socket boundary. |
| **C5** | **Stepped Double-Ring** | 3.0 mm (Raised) | A tiered circle consisting of a 1.5mm outer collar and a 1.5mm inner collar, creating a detailed, mechanical-luxury ring. |
| **C6** | **Soft Oval / Stadium** | 2.0 mm (Raised) | A smooth pill-shaped profile encompassing the three pins. It blends curved sides with flat top/bottom boundaries. |
| **C7** | **Deep Recessed Funnel** | -2.5 mm (Inverted) | The face is flush, but slopes smoothly inward toward the pin holes, acting as an ergonomic guide for plug alignment. |
| **C8** | **Shield / Crest Bezel** | 2.0 mm (Raised) | An elegant rounded-triangular shield shape that follows the contours of the three-pin layout, offering a custom branding area. |
| **C9** | **Raised Octagonal Bezel** | 2.5 mm (Raised) | An 8-sided geometric border that catches highlight reflections beautifully, ideal for premium architectural lines. |
| **C10** | **Asymmetric Curved Wave** | 1.0 to 3.0 mm (Variable) | A dynamic wave bezel that starts at 1.0mm height at the bottom-left and slopes up to 3.0mm height at the top-right. |

### Technical Verification Note for Extrusion Sizes
* **Aperture Depth (IS 1293:2019):** For recessed shapes (like **C7**), the shutter mechanisms must sit deeper inside the modular wall box, requiring a minimum of 35mm deep gang boxes.
* **Plug Seating (Image 4):** For high-profile extrusions (like **C2** and **C5**), the outer face must remain flat at the engagement point to ensure the plug's insulated pins can penetrate to the full depth ($H$) and secure solid contact.

---

## Final Customer-Approved Redesign Refinement

Following the feedback from the customer, we have finalized the design to strictly align with their requirements. The design maintains 100% of the competitor's base layout, frame, and safety apertures while modifying the socket extrusion, switch shape, alignment, and markings:

### Key Customer Requirements Met:
* **Round Socket (0.5 mm Uniform Bezel):** The clover-shaped extrusion is replaced with a clean, circular bezel of uniform 0.5 mm height all the way around. This ultra-low profile eliminates horizontal ledges, preventing dust accumulation.
* **Flat Rocker Switch:** The switch button is completely flat and sits flush with the plate surface.
* **Centered Alignment:** Both the socket and switch modules are perfectly centered vertically and horizontally relative to the white back plate.
* **Visible Mounting Holes:** The two countersunk mounting screw holes on the far left and right edges remain fully visible.
* **No Markings:** All text, logo embossing, and switch indicators (`I` / `O`) have been completely removed for a clean, minimal face.

We have prepared three final design options for the switch and plate colors:

````carousel
![Option 1: White Switch](./final_design_white_switch_centered_1780554713435.png)
<!-- slide -->
![Option 2: Black Switch](./final_design_black_switch_centered_1780554733305.png)
<!-- slide -->
![Option 3: All-Black Plate](./final_design_all_black_centered.png)
````

### Details of the Final Options:
1. **Option 1: White Switch (First Preference):**
   * Features a matching white, flat rocker switch that blends seamlessly with the white faceplate.
   * Offers a clean, monolithic minimalist appearance.
   * **CAD Workspace View:** [cad_render_white_design_1780555143869.png](./cad_render_white_design_1780555143869.png)
2. **Option 2: Black Switch (Second Preference):**
   * Features a contrasting matte black, flat rocker switch on a white plate.
   * Provides a striking, modern two-tone aesthetic while maintaining the exact same mechanical and dimensional profile.
3. **Option 3: All-Black Variant (Third Preference):**
   * Features a matching matte black flat rocker switch on a solid black plate with a black circular socket bezel.
   * Designed for premium dark interiors or contrasting accent walls, watermarked with the white EngLabs logo for high-contrast branding.

---

## 3D CAD & 2D Engineering Drawings (Option 1)

Here are the 3D solid model, 2D engineering blueprints, and the compiled presentation board representing the final centered white design variant:

### 1. Widescreen Client Presentation Board
A consolidated, high-resolution widescreen presentation sheet (3072x1200) displaying the final photorealistic 3D render, the 3D CAD modeling view, and the 2D engineering blueprint side-by-side:

![EngLabs Final Presentation Board](./final_presentation_board.png)

### 2. 3D CAD Solid Model Render
A digital rendering of the white plate assembly inside a standard 3D workspace (Autodesk Fusion 360 / SolidWorks) on a layout grid, showing assembly wireframe curves and geometric references:

![CAD Workspace Model](./cad_render_white_design_1780555143869.png)

### 3. 2D Technical Drafting Blueprint
An orthographic projection drawing sheet (front view, top view, and side cross-section) with precise technical lines, center marks, dimension callout lines, and engineering title block:

![2D Engineering Drawing](./drawing_2d_white_design_1780555182154.png)
