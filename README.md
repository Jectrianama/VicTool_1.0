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
3. [Installation](#installation)
4. [Preparing your data](#preparing-your-data)
5. [Using the application](#using-the-application)
6. [Outputs](#outputs)
7. [Using the processing code in your own scripts](#using-the-processing-code-in-your-own-scripts)
8. [Project structure](#project-structure)
9. [Editing the user interface](#editing-the-user-interface)
10. [Known limitations](#known-limitations)
11. [Acknowledgements](#acknowledgements)
12. [License](#license)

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

## Installation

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
   Its contents are listed on the left panel.
3. **Shape File Path** (optional): select the plots shapefile.
4. **Results Folders Path**: select where results will be written.
   You can also type the paths directly in the three boxes.
5. Tick the indices you want under **Multispectral** and/or **RGB**
   (**All** selects every index in the group).
6. Click **Start Computation!** The progress bar and the status bar show the
   progress. At the end, a summary window lists the outputs and any warnings.

The **ⓘ** button opens the *About* window.

> The **Bands** checkbox, the **Save Polygons** option and the mail icon have
> no effect in version 1.0. If *Save Polygons* is selected, folders are processed as in *Batch Folders*.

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

## Known limitations

- Shapefile and rasters must share the same CRS (no reprojection is done).
- RGB imagery is expected to be **8-bit** (values 0–255).
- Multispectral bands of a folder must be aligned (same grid).
- Processing runs in the interface thread. The window stays responsive, but very
  large orthomosaics are fully loaded into memory.
- The thermal band (`lwir`) is recognized, but no thermal index is offered in the interface yet.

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
