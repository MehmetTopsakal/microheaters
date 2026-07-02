import os
import sys
import matplotlib
# Force matplotlib to run entirely headlessly without seeking a display server
matplotlib.use('Agg') 
import matplotlib.pyplot as plt

# 1. Enforce environment paths for FreeCAD
if "CONDA_PREFIX" in os.environ:
    conda_lib_path = os.path.join(os.environ["CONDA_PREFIX"], "lib")
    if conda_lib_path not in sys.path:
        sys.path.append(conda_lib_path)

import FreeCAD as App
import Part

# 2. Build the Geometry in FreeCAD (The Math)
doc = App.newDocument("CubeInspection")
cube_shape = Part.makeBox(5.0, 5.0, 5.0)

# Save the native file for later GUI inspection if desired
fcstd_output = os.path.abspath("cube_5mm.FCStd")
doc.saveAs(fcstd_output)

# 3. The Hand-Off: Extract raw mathematical coordinates
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Loop through every edge in the FreeCAD shape
for edge in cube_shape.Edges:
    # Discretize(2) extracts the absolute start and end (x,y,z) points of each line
    pts = edge.discretize(Number=2)
    x = [p.x for p in pts]
    y = [p.y for p in pts]
    z = [p.z for p in pts]
    
    # Plot the pure mathematical line in matplotlib
    ax.plot(x, y, z, color='black', linewidth=1.5)

# 4. Format the camera and layout
ax.set_box_aspect([1, 1, 1])     # Lock the aspect ratio so the cube doesn't stretch
ax.view_init(elev=30, azim=45)   # Set a classic isometric viewing angle
ax.axis('off')                   # Hide the graph grid and coordinate axes

# 5. Export to PDF headlessly
pdf_output = os.path.abspath("cube_matplotlib_render.pdf")
plt.savefig(pdf_output, format='pdf', bbox_inches='tight')

print("\n" + "="*50)
print(f"SUCCESS: Native FreeCAD file saved to: {fcstd_output}")
print(f"SUCCESS: Headless PDF rendered to:     {pdf_output}")
print("="*50)