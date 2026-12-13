# -*- coding: utf-8 -*-
"""
Created on Fri Dec 31 15:55:08 2021

@author: jenn_

This module provides the main window and functionality for VICTool 1.0, 
a tool for processing and analyzing vegetation indices from raster images.

Modules:
    - MainWindow: Main application window class that manages the GUI and 
                  connects various components for file processing and 
                  analysis.

Usage:
    Run this script directly to start the VICTool 1.0 application.
"""

import glob
import os
import time
import traceback

from osgeo import gdal
from pandas import DataFrame, concat
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import QApplication, QMessageBox

import image  # noqa: F401  (registers the Qt icon resources)
from interface_Victool import QtWidgets, Ui_MainWindow
from about import Ui_segunda
from file_dialogs import FileDialogs
from band_processing import BandProcessing
from raster_utils import RasterUtils
from rgb_processing import RGBProcessing
from zonal_stats import ZonalStats

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NODATA = -10000.0
RASTER_EXTENSIONS = ('.tif', '.tiff')

# (index name, checkbox attribute, BandProcessing method, required bands)
MULTISPECTRAL_INDICES = [
    ('NDVI', 'NDVI_Box', 'ndvi', ('nir', 'red')),
    ('NDRE', 'NDRE_Box', 'ndre', ('nir', 'red_edge')),
    ('SAVI', 'SAVI_Box', 'savi', ('nir', 'red')),
    ('GNDVI', 'GNDVI_Box', 'gndvi', ('nir', 'green')),
    ('OSAVI', 'OSAVI_Box', 'osavi', ('nir', 'red')),
    ('SR', 'SR_Box', 'sr', ('nir', 'red')),
    ('GVI', 'GVI_Box', 'gvi', ('nir', 'green')),
]

# (index name, checkbox attribute)
RGB_INDEX_BOXES = [('GA', 'GA_Box'), ('GGA', 'GGA_Box'), ('EXG', 'EXG_Box')]


def list_rasters(folder):
    """Returns the sorted GeoTIFF files (.tif/.tiff, any letter case) of a folder."""
    return sorted(f for f in glob.glob(os.path.join(folder, '*'))
                  if os.path.isfile(f) and f.lower().endswith(RASTER_EXTENSIONS))


gdal.PushErrorHandler('CPLQuietErrorHandler')


class MainWindow(QtWidgets.QMainWindow, Ui_MainWindow):
    """
    Main application window class for VICTool 1.0.

    This class handles the initialization of the GUI, manages user interactions, 
    and connects to various processing modules for handling raster images 
    and vegetation index calculations.
    """

    def __init__(self, *args, **kwargs):
        """
        Initialize the main window and setup connections.

        Args:
            *args: Variable length argument list.
            **kwargs: Arbitrary keyword arguments.
        """
        QtWidgets.QMainWindow.__init__(self, *args, **kwargs)
        self.setupUi(self)
        self.file_dialogs = FileDialogs(self)
        self.band_processing = BandProcessing(self)
        self.raster_utils = RasterUtils(self)
        self.rgb_processing = RGBProcessing(self)
        self.zonal_stats = ZonalStats(self) 
        self._setup_connections()       
        
    def _setup_connections(self):
        """
        Setup connections between GUI elements and their corresponding actions.

        Initializes variables for storing raster bands, file paths, and shapefile 
        information. Also, connects buttons and checkboxes to their respective 
        functions for handling user input.
        """
        self.raster = None
        self.lwir = None
        self.nir = None
        self.red = None
        self.blue = None
        self.green = None
        self.red_edge = None
        self.band_ref = None
        self.folder_path = ''
        self.dest_folder = ''
        self.namefile = ''
        self.shape_file = ''
        self.vlyr = None
        self.FolderPathButton.clicked.connect(self.file_dialogs.pick_new_folder)
        self.pushButton_4.clicked.connect(self.open)
        self.shapeFileButton.clicked.connect(self.file_dialogs.pick_shape_file)
        self.outFolderButton.clicked.connect(self.file_dialogs.pick_dest_folder)
        self.pushButton.clicked.connect(self.processbands)
        self.All_Box_multi.setChecked(False)
        self.All_Box_multi.stateChanged.connect(self.on_stateChanged)
        self.checkBox_All_RGB.stateChanged.connect(self.on_stateChangedrgb)
        self.rgbCheckBoxes = [self.GA_Box, self.GGA_Box, self.EXG_Box]
        self.multiCheckBoxes = [self.NDVI_Box, self.GNDVI_Box, self.OSAVI_Box,
                                self.SR_Box, self.NDRE_Box, self.GVI_Box, self.SAVI_Box]
        # Processing mode: "Batch Folders" (default) or "Single Folder"
        self.BatchradioButton_2.setChecked(True)
        self.BatchradioButton_2.toggled.connect(self.on_mode_changed)
        self.SingleradioButton_2.toggled.connect(self.on_mode_changed)
        self.statusBar.showMessage(
            "Welcome to VICTool 1.0!, Please provide an input path")

    def is_single_folder_mode(self):
        """True when the "Single Folder" processing option is selected."""
        return self.SingleradioButton_2.isChecked()

    def on_mode_changed(self, checked=True):
        """Explains in the status bar what the selected processing mode expects."""
        if not checked:
            return
        if self.is_single_folder_mode():
            self.statusBar.showMessage(
                "Single Folder: select a folder that directly contains the .tif files")
        elif self.BatchradioButton_2.isChecked():
            self.statusBar.showMessage(
                "Batch Folders: select a folder with one sub-folder per image set")
   
    def open(self):
        """
        Open a new window to display the 'About' dialog.
        """
        self.ventana = QtWidgets.QMainWindow()
        self.ui = Ui_segunda()
        self.ui.setupUi(self.ventana)
        self.ui.label_2.setPixmap(
            QPixmap(os.path.join(BASE_DIR, 'imagen_logo', 'ViCTool.png')))
        self.ventana.show()

    def on_stateChanged(self, state=True):
        """
        Update the state of multi-spectral checkboxes based on the 'All' checkbox.

        Args:
            state (bool): State of the checkbox (checked or unchecked).
        """
        self.band_processing.update_multi_checkboxes(state)

    def on_stateChangedrgb(self, state=True):
        """
        Update the state of RGB checkboxes based on the 'All RGB' checkbox.

        Args:
            state (bool): State of the checkbox (checked or unchecked).
        """
        self.band_processing.update_rgb_checkboxes(state)

    def processbands(self):
        """
        Process the selected raster bands and calculate various vegetation indices.

        Folders processed depend on the "Process" option: with "Batch Folders"
        every sub-folder of the input folder is an image set; with "Single
        Folder" the input folder itself is the only image set.

        For every image folder:
          * single-band GeoTIFFs (one file per band) -> the selected
            multispectral indices are computed and saved as GeoTIFFs in
            ``<output>/<sub-folder>/<sub-folder>_<INDEX>.tif``;
          * multi-band GeoTIFFs (RGB) -> the selected RGB indices are
            computed for each polygon of the shapefile.
        If a shapefile is provided, the mean value of each saved index raster
        is extracted per polygon and everything is written to a CSV file in
        ``<output>/Folder_analisis``.
        """
        try:
            self.pushButton.setEnabled(False)
            self._run_processing()
        except Exception as exc:  # show the error instead of closing the app
            traceback.print_exc()
            self.statusBar.showMessage("Error: {}".format(exc))
            QMessageBox.critical(self, "VICTool 1.0", "Processing failed:\n\n{}".format(exc))
        finally:
            self.pushButton.setEnabled(True)

    def _selected_multispectral(self):
        return [spec for spec in MULTISPECTRAL_INDICES
                if getattr(self, spec[1]).isChecked()]

    def _selected_rgb(self):
        return [name for name, box in RGB_INDEX_BOXES
                if getattr(self, box).isChecked()]

    def _warn(self, message):
        self.statusBar.showMessage(message)
        QMessageBox.warning(self, "VICTool 1.0", message)

    def _process_multispectral(self, folder, rasters, selected, output, warnings,
                               progress=None):
        """Computes and saves the selected indices of one folder. Returns the saved paths."""
        self.band_processing.GetBands(rasters)
        saved = []
        for i, (name, _box, method, bands) in enumerate(selected):
            if progress:
                progress(i / len(selected))
            arrays = [getattr(self, band) for band in bands]
            if any(a is None for a in arrays):
                missing = [b for b, a in zip(bands, arrays) if a is None]
                warnings.append("{}: {} skipped (missing band: {})".format(
                    os.path.basename(folder), name, ', '.join(missing)))
                continue
            index = getattr(self.band_processing, method)(*arrays, ndv=NODATA)
            saved.append(self.raster_utils.SaveIndexRaster(
                folder, output, index, '_{}.tif'.format(name)))
        return saved

    def _folders_to_process(self):
        """
        Returns the list of image folders to process according to the selected
        mode, or None (after warning the user) if the input does not match it.
        """
        sub_folders = sorted(d for d in glob.glob(os.path.join(self.folder_path, '*'))
                             if os.path.isdir(d))
        has_rasters = bool(list_rasters(self.folder_path))

        if self.is_single_folder_mode():
            if not has_rasters:
                hint = ("\nIt contains sub-folders: use \"Batch Folders\" instead."
                        if sub_folders else "")
                self._warn("Single Folder: the selected folder has no .tif files." + hint)
                return None
            return [self.folder_path]

        if not sub_folders:
            hint = ("\nIt contains .tif files: use \"Single Folder\" instead."
                    if has_rasters else "")
            self._warn("Batch Folders: the input folder must contain one sub-folder "
                       "per image set." + hint)
            return None
        return sub_folders

    def _set_progress(self, done_folders, total_folders, fraction=0.0):
        """Updates the progress bar: completed folders plus a fraction of the current one."""
        self.progressBar.setValue(int(100 * (done_folders + fraction) / total_folders))
        QApplication.processEvents()

    def _run_processing(self):
        st = time.time()

        # Paths typed in the boxes are used even if Enter was not pressed
        self.folder_path = self.lineEdit.text().strip() or self.folder_path
        self.shape_file = self.lineEdit_2.text().strip()
        self.dest_folder = self.lineEdit_3.text().strip() or self.dest_folder
        output = self.dest_folder

        if not self.folder_path or not os.path.isdir(self.folder_path):
            self._warn("Please select a valid input folder.")
            return
        if not output:
            self._warn("Please select an output folder.")
            return
        has_shape = bool(self.shape_file)
        if has_shape and not os.path.isfile(self.shape_file):
            self._warn("The shapefile does not exist:\n{}".format(self.shape_file))
            return

        selected_multi = self._selected_multispectral()
        selected_rgb = self._selected_rgb()
        if not selected_multi and not selected_rgb:
            self._warn("Please select at least one index.")
            return

        folders = self._folders_to_process()
        if folders is None:
            return

        os.makedirs(output, exist_ok=True)
        self.progressBar.setEnabled(True)
        self.progressBar.setValue(0)

        warnings = []
        saved_rasters = []
        rgb_frames = []
        total = len(folders)
        for n, folder in enumerate(folders, start=1):
            def progress(fraction, done=n - 1):
                self._set_progress(done, total, fraction)
            progress(0)
            rasters = list_rasters(folder)
            if not rasters:
                warnings.append("{}: no .tif files".format(os.path.basename(folder)))
            else:
                ds = gdal.Open(rasters[0])
                if ds is None:
                    warnings.append("{}: cannot open {}".format(
                        os.path.basename(folder), os.path.basename(rasters[0])))
                elif ds.RasterCount == 1:
                    if selected_multi:
                        saved_rasters += self._process_multispectral(
                            folder, rasters, selected_multi, output, warnings, progress)
                elif selected_rgb:
                    if not has_shape:
                        warnings.append("{}: RGB indices need a shapefile".format(
                            os.path.basename(folder)))
                    else:
                        for i, f in enumerate(rasters):
                            progress(i / len(rasters))
                            self.statusBar.showMessage(
                                "Computing RGB indices: {}".format(os.path.basename(f)))
                            results_dict, self.namefile = self.zonal_stats.zonal_RGB(
                                self.shape_file, f, nodata_value=NODATA,
                                indices=selected_rgb)
                            rgb_frames.append(DataFrame(results_dict))
                ds = None
            self._set_progress(n, total)

        csv_path = None
        if has_shape and (saved_rasters or rgb_frames):
            self.statusBar.showMessage("Extracting mean values!!...")
            frames = list(rgb_frames)
            for raster in saved_rasters:
                QApplication.processEvents()
                results_dict, self.namefile = self.zonal_stats.zonal_stats(
                    self.shape_file, raster, nodata_value=NODATA)
                frames.append(DataFrame(results_dict))

            folderAnalisis = os.path.join(output, 'Folder_analisis')
            os.makedirs(folderAnalisis, exist_ok=True)
            csv_path = os.path.join(folderAnalisis, self.namefile)
            concat(frames, axis=1).to_csv(csv_path)

        elapsed_time = (time.time() - st) / 60
        print('Execution time: {:.2f} minutes'.format(elapsed_time))
        for w in warnings:
            print('Warning:', w)

        summary = "Done: {} index raster(s) saved in {}".format(len(saved_rasters), output)
        if csv_path:
            summary += "\nZonal statistics: {}".format(csv_path)
        if warnings:
            summary += "\n\nWarnings:\n" + "\n".join(warnings[:15])
            if len(warnings) > 15:
                summary += "\n... ({} more, see console)".format(len(warnings) - 15)
        self.progressBar.setValue(100)
        self.statusBar.showMessage("All Done!!...")
        QMessageBox.information(self, "VICTool 1.0", summary)


if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()
