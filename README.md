# VICTool 1.0 — Vegetation Index Calculation Tool

VICTool is a desktop application (Python + PyQt5 + GDAL) that **batch-computes
vegetation indices** from multispectral and RGB drone/satellite imagery and
**extracts the mean value of each index per plot** (polygon) from a shapefile.

It was developed for crop monitoring (rice) in the framework of the
*RiceClimaRemote* project, but it works with any GeoTIFF imagery that follows
the folder and naming conventions described below.

![VICTool main window](docs/screenshot.png)

---

## Table of contents

1. [Features](#features)
2. [Supported indices](#supported-indices)
3. [Download (no programming needed)](#download-no-programming-needed)
4. [Installation from source (for developers)](#installation-from-source-for-developers)
5. [Preparing your data](#preparing-your-data)
6. [Using the application](#using-the-application)
7. [Outputs](#outputs)
8. [Using the processing code in your own scripts](#using-the-processing-code-in-your-own-scripts)
9. [Project structure](#project-structure)
10. [Editing the user interface](#editing-the-user-interface)
11. [Building the applications](#building-the-applications)
12. [Known limitations](#known-limitations)
13. [Acknowledgements](#acknowledgements)
14. [License](#license)

---

## Features

- Two processing modes: **Batch Folders** processes many image folders at once
  (one sub-folder per flight, date or plot), and **Single Folder** processes one folder of images.
- Detects automatically whether a folder contains **multispectral** imagery
  (one single-band GeoTIFF per band) or **RGB** imagery (one 3-band GeoTIFF).
- Saves every multispectral index as a **georeferenced GeoTIFF** (Float32,
  same extent and projection as the input bands, no-data = `-10000`).
- With a **shapefile of plots**, computes the **mean index value for each polygon**
  and writes all results to a single **CSV** file, ready for statistics.
- Computes the RGB canopy-cover indices **GA**, **GGA** and **EXG** per polygon.
- Reports missing bands, empty folders and other problems at the end of a run
  instead of stopping.

## Supported indices

### Multispectral (from single-band GeoTIFFs)

| Index | Formula | Required bands |
|-------|---------|----------------|
| **NDVI** — Normalized Difference Vegetation Index | (NIR − Red) / (NIR + Red) | NIR, Red |
| **NDRE** — Normalized Difference Red Edge | (NIR − RedEdge) / (NIR + RedEdge) | NIR, Red Edge |
| **GNDVI** — Green NDVI | (NIR − Green) / (NIR + Green) | NIR, Green |
| **SAVI** — Soil Adjusted Vegetation Index | 1.5 · (NIR − Red) / (NIR + Red + 0.5) | NIR, Red |
| **OSAVI** — Optimized SAVI | (NIR − Red) / (NIR + Red + 0.16) | NIR, Red |
| **SR** — Simple Ratio | NIR / Red | NIR, Red |
| **GVI** — Green Vegetation Index (green ratio) | NIR / Green | NIR, Green |

Pixels are set to no-data (`-10000`) when the result is not a finite number,
when all input bands are `0` (image background) or when the value is outside
the valid range of the index: (−1, 1) for NDVI, NDRE, GNDVI and OSAVI;
(−1.5, 1.5) for SAVI; greater than 0 for SR and GVI.

> SAVI and OSAVI include constants (0.5 and 0.16) that assume **surface
> reflectance values between 0 and 1**. Use calibrated reflectance maps
> (e.g. from Pix4D, Agisoft Metashape or OpenDroneMap), not raw digital numbers.

### RGB (from 3-band GeoTIFFs, computed per polygon)

| Index | Definition |
|-------|------------|
| **GA** — Green Area | Fraction of pixels whose hue is between 60° and 180° |
| **GGA** — Greener Area | Fraction of pixels whose hue is between 80° and 180° |
| **EXG** — Excess Green area | ExG = 2g − r − b (r, g, b scaled 0–1); fraction of pixels above the Otsu threshold of ExG |

All three are fractions between 0 and 1. Pure black pixels (0, 0, 0) are
treated as background and ignored by GA and GGA.

## Download (no programming needed)

Ready-to-use versions of VICTool for **Windows**, **Linux** and **macOS** are
on the [**Releases** page](https://github.com/Jectrianama/VicTool_1.0/releases/latest).
They include everything the program needs, so you **do not have to install
Python** or any other software.

| Your computer | File to download |
|---------------|------------------|
| Windows 10 / 11 (64-bit) | `VICTool-<version>-windows-x64.zip` |
| Linux (64-bit) | `VICTool-<version>-linux-x64.tar.gz` |
| Mac with Apple silicon (M1, M2, M3…) | `VICTool-<version>-macos-arm64.zip` |

Each download is about 150 MB and uses about 350 MB once extracted.

### Windows

1. Download the `.zip` file, right-click it and choose **Extract All…**.
2. Open the extracted `VICTool` folder and double-click **`VICTool.exe`**.
   Tip: right-click `VICTool.exe` and choose *Send to ▸ Desktop (create shortcut)*.
3. The first time, Windows may show *"Windows protected your PC"*, because the
   program is not digitally signed. Click **More info ▸ Run anyway**.

Keep `VICTool.exe` inside its folder; it needs the `_internal` folder next to it.

### Linux

1. Download the `.tar.gz` file and extract it (right-click ▸ *Extract here*, or
   `tar -xzf VICTool-*-linux-x64.tar.gz`).
2. Open the `VICTool` folder and run **`VICTool`** (double-click, or `./VICTool` in a terminal).
3. If the window does not open and the terminal mentions the *xcb* plugin,
   install these system libraries (Ubuntu/Debian) and try again:
   `sudo apt install libxcb-xinerama0 libxkbcommon-x11-0 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-render-util0`

### macOS

1. Download the `.zip` file and double-click it to extract **`VICTool.app`**.
   Move it to *Applications* if you like.
2. The first time, macOS blocks it because it is not from an identified developer.
   Try to open it once, then go to **System Settings ▸ Privacy & Security**
   and click **Open Anyway** next to the VICTool message.

## Installation from source (for developers)

VICTool needs **Python 3.8 or newer** and the packages GDAL, NumPy, pandas,
PyQt5, scikit-image and matplotlib.

### Option A — conda (recommended)

GDAL is much easier to install with conda, on Windows, macOS and Linux alike.

```bash
git clone https://github.com/Jectrianama/VicTool_1.0.git
cd VicTool_1.0
conda env create -f environment.yml
conda activate victool
```

### Option B — pip

Install the GDAL library for your operating system first (e.g. `brew install gdal`
on macOS, `sudo apt install gdal-bin libgdal-dev` on Ubuntu). Then install the
Python package with the **same version** as the library:

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install GDAL==$(gdal-config --version)
pip install -r requirements.txt
```

### Run

```bash
python ViCTool1.0.py
```

## Preparing your data

### 1. Folder structure

VICTool has two processing modes, chosen under **Process** in the interface.
In both modes, an *image set* is one folder of GeoTIFFs, and the outputs are named after that folder.

**Batch Folders** (default): select a **parent folder** that contains **one
sub-folder per image set**. Each sub-folder is processed independently.

```
my_flights/                         <- Batch Folders: select this folder
├── 2023_05_12_plotA/               <- multispectral: one GeoTIFF per band
│   ├── 2023_05_12_plotA_blue.tif
│   ├── 2023_05_12_plotA_green.tif
│   ├── 2023_05_12_plotA_red.tif
│   ├── 2023_05_12_plotA_red edge.tif
│   └── 2023_05_12_plotA_nir.tif
├── 2023_05_12_plotB/
│   └── ...
└── 2023_05_12_rgb/                 <- RGB: one or more 3-band GeoTIFFs
    └── 2023_05_12_rgb.tif
```

**Single Folder**: select **one image set**, a folder that directly contains
the `.tif` files (for example `my_flights/2023_05_12_plotA/` above). Only that folder is processed.

If the selected folder does not match the mode, VICTool says so and suggests
the other mode: for example, a folder with `.tif` files and no sub-folders under *Batch Folders*.

A folder is treated as **multispectral** when its first `.tif` file has
**one band**, and as **RGB** when it has **three or more bands** (Red, Green
and Blue must be bands 1, 2 and 3).

### 2. Band file names (multispectral)

The band is recognized from **keywords in the file name** (letter case does not matter):

| Band | Keyword(s) in the file name |
|------|-----------------------------|
| Blue | `blue` |
| Green | `green` |
| Red | `red` |
| Red Edge | `red edge`, `red_edge`, `red-edge`, `rededge` |
| NIR | `nir` |
| Thermal (LWIR) | `lwir` |

Files without a keyword are ignored. If a band needed by an index is missing,
that index is skipped for the folder and listed in the final report.

All bands of a folder must have the **same size, resolution and extent**
(as produced by photogrammetry software when exporting the reflectance maps).

### 3. Shapefile of plots (optional)

- A polygon shapefile (`.shp` with its `.shx`, `.dbf` and `.prj`), with **one polygon per plot**.
- It must use the **same coordinate reference system (CRS)** as the rasters.
  VICTool does not reproject. If they differ, reproject the shapefile first
  (e.g. in QGIS: *Vector ▸ Data Management Tools ▸ Reproject Layer*).
- The CSV rows follow the **order of the polygons in the shapefile** (row 0 = first feature).

Without a shapefile, VICTool only saves the index rasters. RGB indices are
calculated per polygon, so they **require** a shapefile.

## Using the application

1. Under **Process**, choose **Batch Folders** (several image sets) or
   **Single Folder** (one image set). See [Folder structure](#1-folder-structure).
2. **Image Folder(s) Path**: click the folder icon and select the input folder.
   The left panel lists its contents and how VICTool will treat each item
   (*multispectral*, *RGB* or *no .tif files*), so you can check your data
   before processing. Hover over an item to see its full path.
3. **Shape File Path** (optional): select the plots shapefile.
4. **Results Folders Path**: select where results will be written.
   You can also type the paths directly in the three boxes.
5. Tick the indices you want under **Multispectral** and/or **RGB**
   (**All** selects every index in the group).
6. Click **Start Computation!** The progress bar and the status bar show the
   progress. At the end, a summary window lists the outputs and any warnings.

The **ⓘ** button opens the *About* window.

> The interface file (`interface_Victool.ui`) also has a *Bands* checkbox,
> a *Save Polygons* option and a mail button. They are planned for a future
> version and are hidden in version 1.0.

## Outputs

```
results/
├── 2023_05_12_plotA/
│   ├── 2023_05_12_plotA_NDVI.tif
│   ├── 2023_05_12_plotA_NDRE.tif
│   └── ...                          <- one Float32 GeoTIFF per index, no-data = -10000
├── 2023_05_12_plotB/
│   └── ...
└── Folder_analisis/
    └── 2023_05_12.csv               <- only when a shapefile was given
```

**Index rasters**: `<output>/<sub-folder>/<sub-folder>_<INDEX>.tif`. Open them
in QGIS or ArcGIS, or read them with GDAL or rasterio.

**CSV of zonal statistics**: one **row per polygon** and one **column per
raster/index**. The column name is the raster file name without its extension.
Each cell holds the mean of the valid pixels inside the polygon, or is empty
when the polygon has no valid pixels or falls outside the raster:

|   | 2023_05_12_rgb_GGA | 2023_05_12_rgb_GA | 2023_05_12_rgb_EXG | 2023_05_12_plotA_NDVI | 2023_05_12_plotA_NDRE | … |
|---|------|------|------|------|------|---|
| 0 | 0.12 | 0.31 | 0.28 | 0.41 | 0.18 | … |
| 1 | 0.66 | 0.84 | 0.71 | 0.78 | 0.23 | … |

The CSV file name is made from the first three `_`-separated parts of the last
processed raster name (for example, `2023_05_12.csv` for `2023_05_12_plotA_NDVI.tif`),
so naming files with a date prefix gives one CSV per date.
Running VICTool again with the same output folder overwrites files with the same name.

## Using the processing code in your own scripts

The index formulas and the zonal statistics live in plain Python modules, so you
can reuse them without the GUI. The classes print messages through
`main_window.statusBar`, so a small stand-in object is enough:

```python
from types import SimpleNamespace
import numpy as np
from osgeo import gdal
from band_processing import BandProcessing

# Stand-in for the GUI: only a status bar is needed
ui = SimpleNamespace(statusBar=SimpleNamespace(showMessage=print))
bp = BandProcessing(ui)

nir = gdal.Open("plotA_nir.tif").ReadAsArray().astype(np.float32)
red = gdal.Open("plotA_red.tif").ReadAsArray().astype(np.float32)
ndvi = bp.ndvi(nir, red)          # invalid pixels = -10000
```

For the mean value per polygon, use `ZonalStats.zonal_stats(shapefile, raster,
nodata_value=-10000)`. It calls `QApplication.processEvents()`, so create a
`QApplication` first in a script.

## Project structure

| File | Purpose |
|------|---------|
| `ViCTool1.0.py` | Entry point: main window and batch-processing workflow |
| `band_processing.py` | Band detection by file name and multispectral index formulas |
| `rgb_processing.py` | RGB color utilities (hue, GA, GGA, white balance) |
| `zonal_stats.py` | Mean value per polygon (multispectral) and RGB indices per polygon |
| `raster_utils.py` | GDAL helpers to read bands and write GeoTIFFs |
| `file_dialogs.py` | File/folder pickers connected to the interface |
| `interface_Victool.ui` / `interface_Victool.py` | Main window layout (Qt Designer file and generated code) |
| `about.py` | *About* window (generated code) |
| `selftest.py` | Automatic check (`--self-test`) used to verify the packaged applications |
| `packaging/` | PyInstaller recipe (`victool.spec`) and application icon |
| `.github/workflows/build.yml` | Builds and tests the Windows/Linux/macOS applications on GitHub |
| `image.qrc` / `image.py` | Icon resources (Qt resource file and compiled resources) |
| `imagen_logo/` | Icons and logos |
| `docs/` | Documentation images |

## Editing the user interface

The interface is designed with **Qt Designer**. After editing a `.ui` or
`.qrc` file, regenerate the Python code (both tools come with PyQt5):

```bash
pyuic5 interface_Victool.ui -o interface_Victool.py
pyrcc5 image.qrc -o image.py
```

Do not edit `interface_Victool.py`, `about.py` or `image.py` by hand, because
regenerating them overwrites your changes. Put the logic in `ViCTool1.0.py`
and the other modules.

## Building the applications

The downloadable applications are built with [PyInstaller](https://pyinstaller.org)
by **GitHub Actions** (`.github/workflows/build.yml`). GitHub's servers build
the Windows, Linux and macOS versions, so you do not need those computers.

- Every push to `main` builds the three versions and runs a self-test on each.
  Download the results from the run page (*Actions* tab ▸ run ▸ *Artifacts*).
- To **publish a new version**, update the version number in the code, commit
  it, then create and push a tag:

  ```bash
  git tag v1.0.0
  git push origin v1.0.0
  ```

  When the builds pass, a new Release with the three downloads appears on the *Releases* page.

To build on your own computer (you get the version for the system you build on):

```bash
conda activate victool
pip install pyinstaller pillow
pyinstaller packaging/victool.spec --noconfirm
dist/VICTool/VICTool --self-test        # Windows: dist\VICTool\VICTool.exe, macOS: dist/VICTool.app
```

The self-test can also be run from source: `python ViCTool1.0.py --self-test`.

## Known limitations

- Shapefile and rasters must share the same CRS (no reprojection is done).
- RGB imagery is expected to be **8-bit** (values 0–255).
- Multispectral bands of a folder must be aligned (same grid).
- Processing runs in the interface thread. The window stays responsive, but very
  large orthomosaics are fully loaded into memory.
- The thermal band (`lwir`) is recognized, but no thermal index is offered in the interface yet.
- The downloadable applications are not digitally signed, so Windows and macOS
  show a warning the first time (see [Download](#download-no-programming-needed)).
  There is no build for Intel Macs; on those, install from source.

## Acknowledgements

Created by **Jenniffer Carolina Triana Martinez**.

Many thanks to the International Climate Fund from the Flemish Government,
Belgium; the Flanders Research Institute for Agriculture, Fisheries and Food
(ILVO); Corporación Colombiana de Investigación Agropecuaria – Agrosavia; and
Universidad de Ibagué – Unibagué, through the project *"Rice remote
monitoring: climate change resilience and agronomical management practices
for regional adaptation, RiceClimaRemote"*.

Some interface icons come from [SVG Repo](https://www.svgrepo.com/).

## License

Released under the [MIT License](LICENSE).
