# Screen Corner

Measurement guide and research for a rear corner-flattening adapter for the **flat Samsung Odyssey G5 G51C 32-inch monitor**, used with a two-screw under-monitor phone holder.

**Status: measurement and research stage. No finished adapter STL, OpenSCAD file, or validated fit is available yet.**

The intended mounting position is the **bottom-right corner when facing the screen**. The adapter should follow the rear housing on one side and provide a flat surface for the holder's screws on the other.

## Downloads

Go to [Releases](https://github.com/neura-neura/screen-corner/releases/latest) for:

- **Measurement guide (Spanish PDF):** five illustrated pages, dimension arrows, recording spaces, and a full-size paper template.
- **Mount dimensions (JSON):** nominal dimensions extracted from the supplied 3MF mesh.
- **Project bundle (ZIP):** documentation, scripts, measurements, and the guide.
- **SHA256SUMS.txt:** checksums for the downloadable files.

Print the PDF on **US Letter at 100% / Actual Size**, with page fitting disabled. Verify the 50 mm calibration line before using the final-page template. Only the explicitly marked template is full-size; the explanatory diagrams are schematic.

![First page of the measurement guide](docs/guide-preview.png)

## What has been measured

The input was `Basket_Phone_Mount_Project.3mf`, containing the holder and two copies of a screw. Values refer to the digital geometry at its original scale, not to a physical print.

| Feature | Nominal dimension |
| --- | ---: |
| Holder overall width | 76.2 mm |
| Internal throat, without screws | 50.8 mm |
| Screw center spacing | 38.1 mm |
| Screw center above the inner shelf | 12.7 mm |
| Screw tip diameter | approximately 10 mm |
| Screw overall length | 69.85 mm |
| Screw head diameter | approximately 19.05 mm |

The throat dimension is the geometric gap between the holder faces. Usable clamping capacity also depends on screw engagement, print tolerances, and the adapter thickness.

## Monitor identification and research

The connected display reported `LS32CG51x`, consistent with the Samsung Odyssey G5 G51C / S32CG510 family. Its full regional product suffix was not established.

Samsung lists overall dimensions of **719.2 × 434.8 × 93.7 mm without the stand** for the S32CG510EU. Maximum housing depth does **not** establish local corner thickness or curvature.

Searches did not locate a verified downloadable CAD model or dimensioned corner profile for this housing. A Keith Julian Odyssey G5 recreation was visually checked and found to depict a **curved-screen monitor**, so it was rejected as a reference for this flat model. G50D models also describe a different monitor.

The Samsung G51C repair guide includes housing photographs, but the inspected disassembly pages do not supply the required corner radii or dimensions. Search results are not proof that no unindexed model exists.

Sources:

- [Samsung Mexico: G51C support](https://www.samsung.com/mx/support/model/LS32CG510ELXZX/)
- [Samsung Spain: S32CG510EU specifications](https://www.samsung.com/es/monitors/gaming/odyssey-g5-g51c-32-inch-165hz-freesync-qhd-ls32cg510euxen/)
- [Samsung Canada: G51C support and repair-guide download](https://www.samsung.com/ca/support/model/LS32CG512ENXZA/)
- [Keith Julian: Odyssey G5 recreation](https://keithjulian3d.artstation.com/projects/xDagvO)
- [Related lightbar adapter for a different Samsung monitor](https://cults3d.com/en/3d-model/gadget/lightbar-adapter-for-curved-monitor)

The original Spanish research log is retained in [docs/research-notes.es.md](docs/research-notes.es.md). It records intermediate findings; the curved-model verification and 3MF analysis above supersede its earlier unknowns.

## What is still needed

Follow the PDF with a ruler, paper, thin cardboard, scissors, pencil, and tape. Record the holder position (D and H), local thickness at both screw locations (T1 and T2), two vertical profiles, and one horizontal profile. These establish the geometry for a first adapter prototype. Physical fit still needs checking after printing.

Support the holder against the plastic bezel; do not clamp against the active display area.

## Reproduce the analysis and guide

Use Python 3.10+ and install the dependencies in a virtual environment:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/analyze.py /path/to/Basket_Phone_Mount_Project.3mf
python scripts/views.py
python scripts/create_guide.py
```

The analyzer targets the object paths in this specific Bambu Studio project; it is not a general-purpose 3MF assembly or transform reader. Temporary mesh arrays and sections are written under `tmp/pdfs/`. The guide generator produces `output/pdf/guia_medicion_esquina_G51C.pdf` and its measurement JSON.

On macOS the generator uses Arial from the system fonts. Elsewhere, set `GUIDE_FONT` and `GUIDE_FONT_BOLD` to suitable TrueType font paths, such as DejaVu Sans regular and bold. The guide remains in Spanish; repository documentation and release notes are in English.

## Third-party files and attribution

The input 3MF identifies **Somusgrove** as its designer and **Under Monitor Phone Holder Mount** as its title. Its metadata declares **Standard Digital File License**. The input file, extracted meshes, and embedded promotional images are not redistributed here because redistribution permission has not been established. Supply your own authorized copy to reproduce the analysis.

Samsung's repair PDF is also not redistributed; use the official download page linked above. Samsung and Odyssey are trademarks of their respective owners. This is an independent project with no claimed affiliation or endorsement.
