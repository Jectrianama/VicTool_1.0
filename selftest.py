# -*- coding: utf-8 -*-
"""
Automatic self-test for VICTool.

Run with ``python ViCTool1.0.py --self-test [log_file]`` or, for a packaged
build, ``VICTool --self-test [log_file]``. It creates a small synthetic data set
(georeferenced multispectral bands, an RGB image and a shapefile) in a
temporary folder and runs the full processing workflow without opening a
window. Then it checks the output rasters and the CSV values.

It is used by the GitHub Actions build to confirm that each packaged
executable (Windows, Linux, macOS) includes GDAL, PROJ, Qt and the other
libraries correctly.

Exit code 0 = passed, 1 = failed. A report is written to ``log_file`` (useful
for windowed builds, which have no console).
"""

import os
import shutil
import sys
import tempfile
import traceback


def _box(x0, x1, y0, y1):
    return "POLYGON(({0} {2},{1} {2},{1} {3},{0} {3},{0} {2}))".format(x0, x1, y0, y1)


def _make_data(root, gdal, ogr, osr, np):
    """Creates input folders and a shapefile; returns (input_dir, shapefile)."""
    srs = osr.SpatialReference()
    srs.ImportFromEPSG(32618)          # needs the PROJ database -> checks it is bundled
    gt = (500000.0, 0.1, 0.0, 4500000.0, 0.0, -0.1)
    inp = os.path.join(root, "input")

    def write(path, arrays, dtype):
        ds = gdal.GetDriverByName("GTiff").Create(path, 100, 100, len(arrays), dtype)
        ds.SetGeoTransform(gt)
        ds.SetProjection(srs.ExportToWkt())
        for i, a in enumerate(arrays, 1):
            ds.GetRasterBand(i).WriteArray(a)
        ds = None

    ms = os.path.join(inp, "test_ms")
    os.makedirs(ms)
    write(os.path.join(ms, "test_ms_NIR.tif"), [np.full((100, 100), 0.5, np.float32)], gdal.GDT_Float32)
    write(os.path.join(ms, "test_ms_Red.tif"), [np.full((100, 100), 0.1, np.float32)], gdal.GDT_Float32)

    rgb = os.path.join(inp, "test_rgb")
    os.makedirs(rgb)
    write(os.path.join(rgb, "test_rgb.tif"),
          [np.full((100, 100), v, np.uint8) for v in (40, 160, 40)], gdal.GDT_Byte)

    shp = os.path.join(root, "plots.shp")
    vds = ogr.GetDriverByName("ESRI Shapefile").CreateDataSource(shp)
    lyr = vds.CreateLayer("plots", srs, ogr.wkbPolygon)
    feat = ogr.Feature(lyr.GetLayerDefn())
    feat.SetGeometry(ogr.CreateGeometryFromWkt(_box(500002, 500008, 4499992, 4499998)))
    lyr.CreateFeature(feat)
    vds = None
    return inp, shp


def run(main_window_class, log_file=None):
    import faulthandler
    faulthandler.enable()   # print a traceback if the program crashes
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
    lines = []
    log = lines.append
    passed = False
    root = tempfile.mkdtemp(prefix="victool_selftest_")
    try:
        import numpy as np
        import pandas as pd
        from osgeo import gdal, ogr, osr
        from PyQt5 import QtWidgets

        log("Python {}".format(sys.version.split()[0]))
        log("GDAL {}".format(gdal.__version__))
        for name in ("GTiff", "MEM"):
            assert gdal.GetDriverByName(name) is not None, "missing GDAL driver " + name
        for name in ("ESRI Shapefile", "Memory"):
            assert ogr.GetDriverByName(name) is not None, "missing OGR driver " + name

        inp, shp = _make_data(root, gdal, ogr, osr, np)
        out = os.path.join(root, "output")

        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
        messages = []
        for kind in ("information", "warning", "critical"):
            setattr(QtWidgets.QMessageBox, kind,
                    staticmethod(lambda *a, k=kind: messages.append((k, a[2]))))

        window = main_window_class()
        window.BatchradioButton_2.setChecked(True)
        window.lineEdit.setText(inp)
        window.lineEdit_2.setText(shp)
        window.lineEdit_3.setText(out)
        window.NDVI_Box.setChecked(True)
        window.GA_Box.setChecked(True)
        window.processbands()
        app.processEvents()
        for kind, text in messages:
            log("[{}] {}".format(kind, text))

        assert not any(k != "information" for k, _ in messages), "processing reported a problem"
        ndvi_path = os.path.join(out, "test_ms", "test_ms_NDVI.tif")
        assert os.path.isfile(ndvi_path), "NDVI raster not created"
        ndvi = gdal.Open(ndvi_path).ReadAsArray()
        assert abs(float(ndvi[50, 50]) - 2.0 / 3.0) < 1e-4, "unexpected NDVI {}".format(ndvi[50, 50])

        csv_files = os.listdir(os.path.join(out, "Folder_analisis"))
        assert len(csv_files) == 1, "expected one CSV, found {}".format(csv_files)
        df = pd.read_csv(os.path.join(out, "Folder_analisis", csv_files[0]), index_col=0)
        log(df.to_string())
        assert abs(df["test_ms_NDVI"][0] - 2.0 / 3.0) < 1e-4, "unexpected mean NDVI"
        assert abs(df["test_rgb_GA"][0] - 1.0) < 1e-9, "unexpected GA"
        assert window.progressBar.value() == 100, "progress bar did not reach 100%"

        # Destroy the window while the QApplication still exists
        window.close()
        window.deleteLater()
        app.processEvents()
        del window

        passed = True
        log("SELF-TEST PASSED")
    except Exception:
        log(traceback.format_exc())
        log("SELF-TEST FAILED")
    finally:
        shutil.rmtree(root, ignore_errors=True)
        report = "\n".join(lines)
        if log_file:
            with open(log_file, "w", encoding="utf-8") as fh:
                fh.write(report + "\n")
        if sys.stdout is not None:
            print(report)
    return 0 if passed else 1
