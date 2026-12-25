# Compact microheaters for high-temperature nuclear materials research at NSLS-II


[![Opening slide of the video: the manuscript title and authors beside a 3D view of the heater](thumbnail.jpg)](https://youtu.be/SD4JK1kXGB8)

**[Watch the video on YouTube](https://youtu.be/SD4JK1kXGB8)**

This repository contains the editable FreeCAD design, STEP models, and synchrotron diffraction data accompanying the manuscript *AI-assisted development of agent-ready, compact heaters for high-temperature nuclear materials research at NSLS-II* by Noah Berlin and Mehmet Topsakal.


**[Download the complete STEP assembly](final_version_presented_in_the_manuscript/components/combined_assembly.step)** to inspect the design in a STEP-compatible CAD viewer. The [individual STEP files](final_version_presented_in_the_manuscript/components/) include both enclosure halves, heating elements, capillaries, quartz slides, the sample, and the incident and scattered X-ray paths.

## Modify the design

1. Open [heater_designer.ipynb](final_version_presented_in_the_manuscript/heater_designer.ipynb) in Jupyter with the notebook directory as the working directory. Use a Python environment with FreeCAD, NumPy, and PyVista.
2. In the first code cell, replace the author's local library path in `sys.path.append(...)` with your FreeCAD library directory. If the kernel already imports `FreeCAD`, `Part`, and `Import`, remove that line.
3. Edit the geometry parameters and run the cells in order. The notebook renders the parts and writes STEP files to `components/`, including `combined_assembly.step`. Work in a copy if you want to preserve the original exports.

The [earlier design notebooks](_old_versions/) document development iterations. The [manuscript version](final_version_presented_in_the_manuscript/) is the starting point for reproducing the reported geometry.

## Explore the CeO₂ diffraction measurements

Figure 4 compares a hot-air blower (A), an exposed resistive coil (B), and the enclosed heater (C). In the reported tests, heater C reached temperatures above 900 °C within minutes. Heater A took more than three hours. The archived heating runs cover **B and C**.

| Measurement | Files and analysis |
| --- | --- |
| Room-temperature reference | [Refinement notebook](final_version_presented_in_the_manuscript/synchrotron-data/RT/_refine.ipynb) and [Le Bail fit](final_version_presented_in_the_manuscript/synchrotron-data/RT/LeBail_figure.svg). The same directory contains integrated and refined NetCDF data, CeO₂ structures, and GSAS-II instrument parameters. |
| Slow heating | [Heating comparison](final_version_presented_in_the_manuscript/synchrotron-data/in-situ/_figures/slow_heating.svg) and [cavity temperature comparison](final_version_presented_in_the_manuscript/synchrotron-data/in-situ/_figures/slow_cavity_temp.svg) |
| Fast heating and cooling | [Heating and cooling curves](final_version_presented_in_the_manuscript/synchrotron-data/in-situ/_figures/fast_heating.svg) |

**Temperature calibration matters.** The thermocouple measures the cavity, while diffraction tracks thermal expansion of the CeO₂ lattice. In the reported slow-heating test, the cavity reading was lower than the temperature inferred for the specimen. Calibrate the relationship for your experimental geometry before using the thermocouple reading as a sample temperature.

### Regenerate the heating plots

From the repository root, unpack each archive beside its source file so the [plotting notebook](final_version_presented_in_the_manuscript/synchrotron-data/in-situ/_plotter.ipynb) can find the refined NetCDF files.

```bash
cd final_version_presented_in_the_manuscript/synchrotron-data/in-situ
for archive in heater-{B,C}/{slow,fast}_heating.tar.gz; do
    tar -xzf "$archive" -C "$(dirname "$archive")"
done
jupyter lab _plotter.ipynb
```

Run the cells in order with NumPy, Matplotlib, xarray, a NetCDF backend such as netCDF4, and tqdm installed. The room-temperature refinement notebook additionally uses easyXRD, GSAS-II, pyFAI, Fabio, tifffile, and pandas.



## Acknowledgements
This work is supported by the DOE, Office of Nuclear Energy, under DOE Idaho Operations Office Contract DE-AC07-05ID14517, as part of a Nuclear Science User Facilities Instrument Scientist Support project. This research used resources at 28-ID-2 (XPD) beamline of the National Synchrotron Light Source II, a U.S. Department of Energy (DOE) Office of Science User Facility operated for the DOE Office of Science by Brookhaven National Laboratory under Contract No. DE-SC0012704. Noah Berlin was supported in part by the U.S. Department of Energy, Office of Science, Office of Workforce Development for Teachers and Scientists (WDTS) under the Science Undergraduate Laboratory Internships Program (SULI). We acknowledge Brenden Heidrich, Collin Knight, Jeff Giglio (NSUF). We also thank Jianming Bai, Sanjit Ghose, and Hui Zhong (NSLS-II) for fruitful discussions.

## Contributors

Noah Berlin significantly contributed to this study while he was a Science Undergraduate Laboratory Internships Program (SULI) intern at BNL in Summer 2026. Here is a link to his LinkedIn profile (https://www.linkedin.com/in/noah-berlin/).

## License
Released under the [BSD 3-Clause License](LICENSE).

