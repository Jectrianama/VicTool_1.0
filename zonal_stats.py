#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Aug  9 18:33:29 2024

@author: jenn
"""

import os
import re

import numpy as np
from osgeo import gdal, ogr
from osgeo.gdalconst import GA_ReadOnly
from PyQt5.QtWidgets import QApplication
from skimage.filters import threshold_otsu
from rgb_processing import RGBProcessing

RGB_INDICES = ('GGA', 'GA', 'EXG')


class ZonalStats:
    """
    A class for computing zonal statistics and RGB indices from raster data based on vector shapes.

    The vector file (e.g. a shapefile with one polygon per plot) must use the
    same coordinate reference system as the rasters.

    Attributes:
    ----------
    main_window : object
        The main application window or controller that holds application-wide data and methods.
    rgb_processing : RGBProcessing
        An instance of the RGBProcessing class for processing RGB images.
    """

    def __init__(self, main_window):
        """
        Initializes the ZonalStats object.

        Parameters:
        ----------
        main_window : object
            The main application window or controller that holds application-wide data and methods.
        """
        self.main_window = main_window
        self.rgb_processing = RGBProcessing(self)

    def bbox_to_pixel_offsets(self, gt, bbox):
        """
        Converts bounding box coordinates to pixel offsets based on the geotransform.

        Parameters:
        ----------
        gt : tuple
            A tuple representing the geotransform of the raster dataset.
        bbox : tuple
            A tuple representing the bounding box coordinates (min_x, max_x, min_y, max_y).

        Returns:
        -------
        tuple
            A tuple (x1, y1, xsize, ysize) representing the pixel offsets and size of the bounding box.
        """
        originX = gt[0]
        originY = gt[3]
        pixel_width = gt[1]
        pixel_height = gt[5]
        x1 = int((bbox[0] - originX) / pixel_width)
        x2 = int((bbox[1] - originX) / pixel_width) + 1
        y1 = int((bbox[3] - originY) / pixel_height)
        y2 = int((bbox[2] - originY) / pixel_height) + 1
        xsize = x2 - x1
        ysize = y2 - y1
        return (x1, y1, xsize, ysize)

    @staticmethod
    def clip_offsets(offsets, raster_xsize, raster_ysize):
        """
        Clips pixel offsets (x1, y1, xsize, ysize) to the raster extent.

        Returns None when the window does not overlap the raster.
        """
        x1, y1, xsize, ysize = offsets
        x2, y2 = x1 + xsize, y1 + ysize
        x1, y1 = max(x1, 0), max(y1, 0)
        x2, y2 = min(x2, raster_xsize), min(y2, raster_ysize)
        if x2 <= x1 or y2 <= y1:
            return None
        return (x1, y1, x2 - x1, y2 - y1)

    @staticmethod
    def output_csv_name(raster_path):
        """CSV file name built from the first three '_'/'.'-separated parts of the raster name."""
        return '_'.join(re.split("[_.]", os.path.basename(raster_path))[:3]) + '.csv'

    def _iter_feature_windows(self, vector_path, rds):
        """
        Yields, for each polygon of the vector layer, a tuple
        (src_offset, polygon_mask) where src_offset is the raster window
        (x1, y1, xsize, ysize) covering the polygon and polygon_mask is a
        boolean array that is True inside the polygon. Yields (None, None)
        for polygons that do not overlap the raster, so the output keeps one
        row per polygon.
        """
        vds = ogr.Open(vector_path, GA_ReadOnly)
        if vds is None:
            raise RuntimeError(f"Cannot open vector file: {vector_path}")
        vlyr = vds.GetLayer(0)
        self.main_window.vlyr = vlyr
        rgt = rds.GetGeoTransform()

        mem_drv = ogr.GetDriverByName('Memory')
        driver = gdal.GetDriverByName('MEM')

        vlyr.ResetReading()
        feat = vlyr.GetNextFeature()
        while feat is not None:
            QApplication.processEvents()
            geom = feat.geometry()
            src_offset = None
            if geom is not None:
                src_offset = self.clip_offsets(
                    self.bbox_to_pixel_offsets(rgt, geom.GetEnvelope()),
                    rds.RasterXSize, rds.RasterYSize)

            if src_offset is None:
                yield None, None
            else:
                new_gt = (
                    (rgt[0] + (src_offset[0] * rgt[1])),
                    rgt[1],
                    0.0,
                    (rgt[3] + (src_offset[1] * rgt[5])),
                    0.0,
                    rgt[5]
                )
                mem_ds = mem_drv.CreateDataSource('out')
                mem_layer = mem_ds.CreateLayer('poly', None, ogr.wkbPolygon)
                mem_layer.CreateFeature(feat.Clone())

                rvds = driver.Create('', src_offset[2], src_offset[3], 1, gdal.GDT_Byte)
                rvds.SetGeoTransform(new_gt)
                gdal.RasterizeLayer(rvds, [1], mem_layer, burn_values=[1])
                polygon_mask = rvds.ReadAsArray().astype(bool)
                rvds = None
                mem_ds = None
                yield src_offset, polygon_mask

            feat = vlyr.GetNextFeature()

        vds = None

    def zonal_stats(self, vector_path, raster_path, nodata_value=None, global_src_extent=False):
        """
        Computes zonal statistics (mean) for a raster dataset based on vector shapes.

        Parameters:
        ----------
        vector_path : str
            Path to the vector file (e.g., shapefile) containing the zones of interest.
        raster_path : str
            Path to the raster file from which to compute statistics.
        nodata_value : float, optional
            The value representing no data in the raster. Pixels with this value are ignored.
        global_src_extent : bool, optional
            Kept for backwards compatibility; the raster is always read per polygon.

        Returns:
        -------
        tuple
            A tuple containing:
            - A dictionary whose key is the raster file name (without extension) and whose value is the list of means
              (NaN for polygons without valid pixels).
            - The filename for output CSV results.
        """
        rds = gdal.Open(raster_path, GA_ReadOnly)
        if rds is None:
            raise RuntimeError(f"Cannot open raster: {raster_path}")
        rb = rds.GetRasterBand(1)

        # Column name: raster file name without extension, e.g. "plotA_NDVI"
        keys = os.path.splitext(os.path.basename(raster_path))[0]
        results = []

        if nodata_value is not None:
            nodata_value = float(nodata_value)
            rb.SetNoDataValue(nodata_value)

        for src_offset, polygon_mask in self._iter_feature_windows(vector_path, rds):
            if src_offset is None:
                results.append(np.nan)
                continue
            src_array = rb.ReadAsArray(*src_offset).astype(np.float64)
            invalid = ~polygon_mask | ~np.isfinite(src_array)
            if nodata_value is not None:
                invalid |= src_array == nodata_value
            values = src_array[~invalid]
            results.append(float(values.mean()) if values.size else np.nan)

        self.main_window.namefile = self.output_csv_name(raster_path)
        rds = None
        return {keys: results}, self.main_window.namefile

    def zonal_RGB(self, vector_path, raster_path, nodata_value=None, global_src_extent=False,
                  indices=RGB_INDICES):
        """
        Computes RGB indices (GGA, GA, EXG) for a raster dataset based on vector shapes.

        The first three bands are read as Red, Green and Blue with 8-bit values (0-255).

        Parameters:
        ----------
        vector_path : str
            Path to the vector file (e.g., shapefile) containing the zones of interest.
        raster_path : str
            Path to the raster file from which to compute RGB indices.
        nodata_value : float, optional
            The value representing no data in the raster. Pixels with this value are ignored.
        global_src_extent : bool, optional
            Kept for backwards compatibility; the raster is always read per polygon.
        indices : iterable of str, optional
            Which indices to compute: any of 'GGA', 'GA', 'EXG'.

        Returns:
        -------
        tuple
            A tuple containing:
            - A dictionary with keys representing the raster filename and values as lists of computed RGB indices.
            - The filename for output CSV results.
        """
        rds = gdal.Open(raster_path, GA_ReadOnly)
        if rds is None:
            raise RuntimeError(f"Cannot open raster: {raster_path}")
        if rds.RasterCount < 3:
            raise RuntimeError(f"RGB raster needs at least 3 bands: {raster_path}")

        bands = [rds.GetRasterBand(i) for i in (1, 2, 3)]
        # Column prefix: raster file name without extension, e.g. "plotA_GA"
        keys = os.path.splitext(os.path.basename(raster_path))[0] + '_'
        indices = [i for i in RGB_INDICES if i in indices]
        results = {name: [] for name in indices}

        if nodata_value is not None:
            nodata_value = float(nodata_value)

        for src_offset, polygon_mask in self._iter_feature_windows(vector_path, rds):
            pixels = None
            if src_offset is not None:
                arrays = [b.ReadAsArray(*src_offset).astype(np.float64) for b in bands]
                valid = polygon_mask.copy()
                for a in arrays:
                    valid &= np.isfinite(a)
                    if nodata_value is not None:
                        valid &= a != nodata_value
                pixels = np.stack([a[valid] for a in arrays], axis=-1)  # (n_pixels, 3)

            if pixels is None or pixels.shape[0] == 0:
                for name in indices:
                    results[name].append(np.nan)
                continue

            if 'GGA' in results:
                results['GGA'].append(self.rgb_processing.getGGA(pixels))
            if 'GA' in results:
                results['GA'].append(self.rgb_processing.getGA(pixels))
            if 'EXG' in results:
                r, g, b = (pixels[:, 0] / 255, pixels[:, 1] / 255, pixels[:, 2] / 255)
                exg = 2 * g - r - b
                if np.ptp(exg) == 0:
                    results['EXG'].append(0.0)
                else:
                    thresh = threshold_otsu(exg)
                    results['EXG'].append(float((exg > thresh).sum()) / exg.size)

        self.main_window.namefile = self.output_csv_name(raster_path)
        rds = None
        return {keys + name: values for name, values in results.items()}, self.main_window.namefile
