import os
import sys
import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt

# 1. Enforce environment paths for FreeCAD
if "CONDA_PREFIX" in os.environ:
    conda_lib_path = os.path.join(os.environ["CONDA_PREFIX"], "lib")
    if conda_lib_path not in sys.path:
        sys.path.append(conda_lib_path)

import FreeCAD as App
import Part

doc = App.newDocument("Bottom_Enclosure_Generator")

# 2. EXTRACTED GEOMETRY (Maintaining Exact Original Coordinates)

# Base and main cavity
base_box_bottom = Part.makeBox(47, 38, 22, App.Vector(-23.5, -19.0, -22.0))
pocket_bottom = Part.makeBox(31, 27.0, 18.0, App.Vector(-15.5, -13.5, -18.0))
body = base_box_bottom.cut(pocket_bottom)

# Internal bridge structure
bridge_bottom = Part.makeBox(31.0, 10.0, 18.0, App.Vector(-15.5, -5.0, -18.0))
body = body.fuse(bridge_bottom)

# Sub-borders and slots
border_base_bb = Part.makeBox(31.0, 8.5, 5.0, App.Vector(-15.5, -13.5, -18.0))
border_slot_bb = Part.makeBox(25.0, 6.5, 5.0, App.Vector(-12.5, -12.5, -18.0))
body = body.fuse(border_base_bb.cut(border_slot_bb))

border_base_bf = Part.makeBox(31.0, 8.5, 5.0, App.Vector(-15.5, 5.0, -18.0))
border_slot_bf = Part.makeBox(25.0, 6.5, 5.0, App.Vector(-12.5, 6.0, -18.0))
body = body.fuse(border_base_bf.cut(border_slot_bf))

# Vertical wire channels
wire_hole_BL_bot = Part.makeCylinder(1, 22, App.Vector(-13.75, -9.25, 0.0), App.Vector(0, 0, -1))
wire_hole_BR_bot = Part.makeCylinder(1, 22, App.Vector(13.75, -9.25, 0.0), App.Vector(0, 0, -1))
wire_hole_FL_bot = Part.makeCylinder(1, 22, App.Vector(-13.75, 9.25, 0.0), App.Vector(0, 0, -1))
wire_hole_FR_bot = Part.makeCylinder(1, 22, App.Vector(13.75, 9.25, 0.0), App.Vector(0, 0, -1))
body = body.cut(wire_hole_BL_bot).cut(wire_hole_BR_bot).cut(wire_hole_FL_bot).cut(wire_hole_FR_bot)

# Symmetric Core Cutouts
cut_mid = Part.makeCylinder(14, 8, App.Vector(0, -4.0, 0.0), App.Vector(0, 1, 0))
cut_front = Part.makeCylinder(13, 1, App.Vector(0, -5.0, 0.0), App.Vector(0, 1, 0))
cut_back = Part.makeCylinder(13, 1, App.Vector(0, 4.0, 0.0), App.Vector(0, 1, 0))
arch_cutout = cut_mid.fuse(cut_front).fuse(cut_back)
body = body.cut(arch_cutout)

y_positions = [-17.0, -15.0, 15.0, 17.0]
for y in y_positions:
    s_cyl = Part.makeCylinder(7.6, 1.0, App.Vector(0, y, 0.0), App.Vector(0, 1, 0))
    body = body.cut(s_cyl)

# Optical Bore Holes
hole_left = Part.makeCylinder(2.0, 19, App.Vector(0, -19.0, -0.8), App.Vector(0, 1, 0))
hole_right_cone = Part.makeCone(0.5, 5.231, 19.0, App.Vector(0, 0, 0.0), App.Vector(0, 1, 0))
body = body.cut(hole_left).cut(hole_right_cone)

# Corner Screw Holes
corners = [(20.0, 16.0), (20.0, -16.0), (-20.0, 16.0), (-20.0, -16.0)]
for cx, cy in corners:
    screw_hole = Part.makeCylinder(2.5, 50, App.Vector(cx, cy, -25.0), App.Vector(0, 0, 1))
    body = body.cut(screw_hole)

# Thermocouple Split Hole
tc_split_hole = Part.makeCylinder(1, 23.5, App.Vector(-23.5, -5.0, 0.0), App.Vector(1, 0, 0))
body = body.cut(tc_split_hole)

# 3. SAVE NATIVE FCSTD FILE
enclosure_obj = doc.addObject("Part::Feature", "Bottom_Enclosure")
enclosure_obj.Shape = body
doc.recompute()

fcstd_output = os.path.abspath("bottom_enclosure.FCStd")
doc.saveAs(fcstd_output)

# 4. MATHEMATICAL EXTRACTION AND HEADLESS RENDERING
print("Extracting edge topology... (This may take a moment due to CSG complexity)")
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

for edge in body.Edges:
    # We must use a higher discretization number here so the bore holes 
    # look like actual circles instead of jagged triangles
    pts = edge.discretize(Number=20)
    x = [p.x for p in pts]
    y = [p.y for p in pts]
    z = [p.z for p in pts]
    
    # Use a very thin line width to help manage the visual clutter
    ax.plot(x, y, z, color='black', linewidth=0.4)

# Force the aspect ratio to closely match your physical dimensions (47x38x22)
# so the enclosure doesn't get mathematically squished into a perfect cube
ax.set_box_aspect([47, 38, 22]) 
ax.view_init(elev=35, azim=-55) 
ax.axis('off')

pdf_output = os.path.abspath("bottom_enclosure_wireframe.pdf")
plt.savefig(pdf_output, format='pdf', bbox_inches='tight')

print("\n" + "="*50)
print(f"SUCCESS: Native Geometry saved to: {fcstd_output}")
print(f"SUCCESS: Wireframe Vector saved to: {pdf_output}")
print("="*50)