import os
import sys

# Enforce environment paths
if "CONDA_PREFIX" in os.environ:
    conda_lib_path = os.path.join(os.environ["CONDA_PREFIX"], "lib")
    if conda_lib_path not in sys.path:
        sys.path.append(conda_lib_path)

import FreeCAD as App
import Part

# Create a clean project document
doc = App.newDocument("CubeInspection")

# Build the solid 5x5x5mm cube
cube_shape = Part.makeBox(5.0, 5.0, 5.0)
cube_obj = doc.addObject("Part::Feature", "Cube5mm")
cube_obj.Shape = cube_shape

# Recompute and compile the geometry database
doc.recompute()

# SAVE NATIVE FILE: This will work perfectly
fcstd_output_path = os.path.expanduser("cube_5mm.FCStd")
doc.saveAs(fcstd_output_path)

print(f"SUCCESS: Native project file created at {fcstd_output_path}")
print("To inspect the shape, open this file using the FreeCAD Desktop Application.")