## Measurement guide and research baseline

First public release of Screen Corner, a project for a corner-flattening adapter for the **flat Samsung Odyssey G5 G51C 32-inch monitor** and a two-screw under-monitor phone holder.

### Included

- Five-page illustrated measurement guide in **Spanish**, including dimension arrows, measurement recording spaces, and a full-size paper template.
- Nominal holder dimensions extracted from the supplied 3MF at its original scale.
- English README, research notes, and Python scripts for reproducing the mesh analysis and PDF.
- A project ZIP and SHA-256 checksums.

### Printing the guide

Use **US Letter, 100% / Actual Size**, with page fitting disabled. Check the 50 mm calibration line. The final-page template is full-size; other diagrams are schematic.

### Current limitations

This release contains **no finished adapter STL or OpenSCAD model**. The monitor's local corner geometry still needs to be recorded using the guide, and a future prototype will require a physical fit check. Digital dimensions do not guarantee printed tolerances or usable clamping capacity.

The original third-party 3MF, extracted meshes, and Samsung repair PDF are not redistributed. Attribution and official reference links are in the README.

### Validation

Python scripts passed syntax compilation, and the section/projection script ran against the saved mesh arrays. The existing five-page PDF was previously rendered and visually reviewed. The source 3MF is no longer present at its original local path, so a fresh end-to-end extraction was not repeated for this release.
