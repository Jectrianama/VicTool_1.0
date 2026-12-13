"""
Created on Wed Aug  7 19:23:18 2024

@author: jenn

This module provides the `BandProcessing` class, which is responsible for
processing various raster bands from multispectral and RGB images. It includes
methods for updating checkboxes, extracting specific bands from images, and
calculating various vegetation and thermal indices.
"""

import os

import numpy as np
from osgeo import gdal
from PyQt5.QtWidgets import QApplication
from raster_utils import RasterUtils

# Keywords searched (case-insensitively) in the file name to identify each band.
# Order matters: "red edge" must be checked before "red".
BAND_KEYWORDS = [
    ('blue', ('blue',)),
    ('green', ('green',)),
    ('lwir', ('lwir',)),
    ('red_edge', ('red edge', 'red_edge', 'red-edge', 'rededge')),
    ('nir', ('nir',)),
    ('red', ('red',)),
]


class BandProcessing:
    """
    A class used to process and analyze raster bands from multispectral and RGB images.

    Attributes
    ----------
    main_window : object
        The main window of the application, which contains the UI components.
    raster_utils : RasterUtils
        An instance of the RasterUtils class for handling raster operations.

    Methods
    -------
    update_multi_checkboxes(state)
        Updates the state of all multi-checkboxes in the UI.
    update_rgb_checkboxes(state)
        Updates the state of all RGB-checkboxes in the UI.
    GetBands(folder)
        Extracts specific bands (e.g., NIR, red, green) from the provided folder of raster files.
    Get_rgbBands(folder)
        Extracts RGB bands from the provided folder of raster files and prepares them for further processing.
    ndvi(nirband, redband, ndv=-10000.0)
        Computes the Normalized Difference Vegetation Index (NDVI) using NIR and red bands.
    savi(nir, red, ndv=-10000.0)
        Computes the Soil Adjusted Vegetation Index (SAVI) using NIR and red bands.
    osavi(nir, red, ndv=-10000.0)
        Computes the Optimized Soil Adjusted Vegetation Index (OSAVI) using NIR and red bands.
    sr(nir, red, ndv=-10000.0)
        Computes the Simple Ratio (SR) vegetation index using NIR and red bands.
    gvi(nir, green, ndv=-10000.0)
        Computes the Green Vegetation Index (GVI) using NIR and green bands.
    gndvi(nir, green, ndv=-10000.0)
        Computes the Green Normalized Difference Vegetation Index (GNDVI) using NIR and green bands.
    ndre(nirband, nearedband, ndv=-10000.0)
        Computes the Normalized Difference Red Edge (NDRE) index using NIR and red edge bands.
    nlwir(lwir, ndv=-10000.0)
        Scales the LWIR band (stored in hundredths of a degree) to degrees.
    """

    def __init__(self, main_window):
        """
        Initializes the BandProcessing class with the main window and raster utilities.

        Parameters
        ----------
        main_window : object
            The main window of the application, which contains the UI components.
        """
        self.main_window = main_window
        self.raster_utils = RasterUtils(self)

    def update_multi_checkboxes(self, state):
        """
        Updates the state of all multi-checkboxes in the UI.

        Parameters
        ----------
        state : int
            The state to set for the multi-checkboxes (e.g., checked or unchecked).
        """
        for checkBox in self.main_window.multiCheckBoxes:
            checkBox.setCheckState(state)

    def update_rgb_checkboxes(self, state):
        """
        Updates the state of all RGB-checkboxes in the UI.

        Parameters
        ----------
        state : int
            The state to set for the RGB-checkboxes (e.g., checked or unchecked).
        """
        for checkBox in self.main_window.rgbCheckBoxes:
            checkBox.setCheckState(state)

    @staticmethod
    def identify_band(path):
        """
        Returns the band name ('blue', 'green', 'lwir', 'red_edge', 'nir', 'red')
        detected in the file name, or None if no keyword matches.
        The comparison is case-insensitive.
        """
        name = os.path.basename(path).lower()
        for band, keywords in BAND_KEYWORDS:
            if any(k in name for k in keywords):
                return band
        return None

    def GetBands(self, folder):
        """
        Extracts specific bands (e.g., NIR, red, green) from the provided folder of raster files.

        The band is identified from the file name (case-insensitive), e.g.
        ``plot1_NIR.tif``, ``plot1_red edge.tif``. Bands are read as float32.

        Parameters
        ----------
        folder : list of str
            A list of file paths to the raster files from which bands will be extracted.
        """
        self.main_window.statusBar.showMessage("Reading bands...")
        self.main_window.lwir = None
        self.main_window.nir = None
        self.main_window.red = None
        self.main_window.blue = None
        self.main_window.green = None
        self.main_window.red_edge = None

        for f in folder:
            band = self.identify_band(f)
            if band is None:
                continue
            # Used as georeferencing template when saving the index rasters
            self.main_window.band_ref = gdal.Open(f)
            self.main_window.statusBar.showMessage(
                "Reading band: {}".format(os.path.basename(f)))
            QApplication.processEvents()
            data = self.raster_utils.getRasterBand(f).astype(np.float32)
            setattr(self.main_window, band, data)

        self.main_window.statusBar.showMessage("Bands loaded")

    def Get_rgbBands(self, folder):
        """
        Extracts RGB bands from the provided folder of raster files and prepares them for further processing.

        Parameters
        ----------
        folder : list of str
            A list of file paths to the raster files from which RGB bands will be extracted.
        """
        self.main_window.statusBar.showMessage("Reading bands...")
        self.raster = None

        for f in folder:
            r = self.raster_utils.getRasterBand(f, band=1)
            self.raster = np.zeros((r.shape[0], r.shape[1], 3)).astype(np.uint8)
            self.raster[:, :, 0] = self.raster_utils.getRasterBand(f, band=1)
            self.raster[:, :, 1] = self.raster_utils.getRasterBand(f, band=2)
            self.raster[:, :, 2] = self.raster_utils.getRasterBand(f, band=3)

            self.image = self.raster
            self.R = self.image[:, :, 0] / 255
            self.G = self.image[:, :, 1] / 255
            self.B = self.image[:, :, 2] / 255

    @staticmethod
    def _finalize(index, inputs, ndv, vmin=None, vmax=None):
        """
        Replaces invalid pixels of an index with the no-data value.

        A pixel is invalid when it is NaN/inf, when all input bands are 0
        (image background) or when it falls outside the open range (vmin, vmax).
        """
        index = np.asarray(index, dtype=np.float32)
        invalid = ~np.isfinite(index)
        background = np.ones(index.shape, dtype=bool)
        for band in inputs:
            background &= (band == 0)
        invalid |= background
        if vmin is not None:
            invalid |= index <= vmin
        if vmax is not None:
            invalid |= index >= vmax
        index[invalid] = ndv
        return index

    def _status(self, message):
        self.main_window.statusBar.showMessage(message)

    def ndvi(self, nirband, redband, ndv=-10000.0):
        """
        Computes the Normalized Difference Vegetation Index (NDVI) using NIR and red bands.

        NDVI = (NIR - Red) / (NIR + Red). Valid range: (-1, 1).

        Parameters
        ----------
        nirband : numpy.ndarray
            The near-infrared band.
        redband : numpy.ndarray
            The red band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The NDVI values.
        """
        self._status("Computing NDVI...")
        with np.errstate(divide='ignore', invalid='ignore'):
            ndviband = (nirband - redband) / (nirband + redband)
        return self._finalize(ndviband, (nirband, redband), ndv, -1, 1)

    def savi(self, nir, red, ndv=-10000.0):
        """
        Computes the Soil Adjusted Vegetation Index (SAVI) using NIR and red bands.

        SAVI = 1.5 * (NIR - Red) / (NIR + Red + 0.5). Valid range: (-1.5, 1.5).
        Bands are expected as reflectance (0-1).

        Parameters
        ----------
        nir : numpy.ndarray
            The near-infrared band.
        red : numpy.ndarray
            The red band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The SAVI values.
        """
        self._status("Computing SAVI...")
        with np.errstate(divide='ignore', invalid='ignore'):
            saviband = 1.5 * (nir - red) / (nir + red + 0.5)
        return self._finalize(saviband, (nir, red), ndv, -1.5, 1.5)

    def osavi(self, nir, red, ndv=-10000.0):
        """
        Computes the Optimized Soil Adjusted Vegetation Index (OSAVI) using NIR and red bands.

        OSAVI = (NIR - Red) / (NIR + Red + 0.16). Valid range: (-1, 1).
        Bands are expected as reflectance (0-1).

        Parameters
        ----------
        nir : numpy.ndarray
            The near-infrared band.
        red : numpy.ndarray
            The red band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The OSAVI values.
        """
        self._status("Computing OSAVI...")
        with np.errstate(divide='ignore', invalid='ignore'):
            osaviband = (nir - red) / (nir + red + 0.16)
        return self._finalize(osaviband, (nir, red), ndv, -1, 1)

    def sr(self, nir, red, ndv=-10000.0):
        """
        Computes the Simple Ratio (SR) vegetation index using NIR and red bands.

        SR = NIR / Red. Valid range: (0, +inf).

        Parameters
        ----------
        nir : numpy.ndarray
            The near-infrared band.
        red : numpy.ndarray
            The red band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The SR values.
        """
        self._status("Computing SR...")
        with np.errstate(divide='ignore', invalid='ignore'):
            srband = nir / red
        return self._finalize(srband, (nir, red), ndv, vmin=0)

    def gvi(self, nir, green, ndv=-10000.0):
        """
        Computes the Green Vegetation Index (GVI) using NIR and green bands.

        GVI = NIR / Green (green ratio). Valid range: (0, +inf).

        Parameters
        ----------
        nir : numpy.ndarray
            The near-infrared band.
        green : numpy.ndarray
            The green band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The GVI values.
        """
        self._status("Computing GVI...")
        with np.errstate(divide='ignore', invalid='ignore'):
            gviband = nir / green
        return self._finalize(gviband, (nir, green), ndv, vmin=0)

    def gndvi(self, nir, green, ndv=-10000.0):
        """
        Computes the Green Normalized Difference Vegetation Index (GNDVI) using NIR and green bands.

        GNDVI = (NIR - Green) / (NIR + Green). Valid range: (-1, 1).

        Parameters
        ----------
        nir : numpy.ndarray
            The near-infrared band.
        green : numpy.ndarray
            The green band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The GNDVI values.
        """
        self._status("Computing GNDVI...")
        with np.errstate(divide='ignore', invalid='ignore'):
            gndviband = (nir - green) / (nir + green)
        return self._finalize(gndviband, (nir, green), ndv, -1, 1)

    def ndre(self, nirband, nearedband, ndv=-10000.0):
        """
        Computes the Normalized Difference Red Edge (NDRE) index using NIR and red edge bands.

        NDRE = (NIR - RedEdge) / (NIR + RedEdge). Valid range: (-1, 1).

        Parameters
        ----------
        nirband : numpy.ndarray
            The near-infrared band.
        nearedband : numpy.ndarray
            The red edge band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The NDRE values.
        """
        self._status("Computing NDRE...")
        with np.errstate(divide='ignore', invalid='ignore'):
            ndreband = (nirband - nearedband) / (nirband + nearedband)
        return self._finalize(ndreband, (nirband, nearedband), ndv, -1, 1)

    def nlwir(self, lwir, ndv=-10000.0):
        """
        Scales the LWIR band, stored in hundredths of a degree, to degrees
        (value * 0.01). Pixels equal to 0 are treated as background.

        Parameters
        ----------
        lwir : numpy.ndarray
            The long-wave infrared band.
        ndv : float, optional
            The no-data value to assign to invalid pixels (default is -10000.0).

        Returns
        -------
        numpy.ndarray
            The scaled LWIR values.
        """
        self._status("Computing Normalized LWIR...")
        nlwir = np.asarray(lwir, dtype=np.float32) * 0.01
        return self._finalize(nlwir, (lwir,), ndv)
