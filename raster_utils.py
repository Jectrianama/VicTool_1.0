#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug  7 19:23:53 2024

@author: jenn
"""

from osgeo import gdal
import os

class RasterUtils:
    """
    A utility class for handling raster data operations using the GDAL library.

    This module provides functionalities for managing and processing raster data, including:
    - Reading specific raster bands from a dataset.
    - Creating new raster files from existing datasets with new data.
    - Creating new raster files from a template dataset with specified data and no-data value.
    - Saving raster indices to a specified output directory.

    Methods:
    - getRasterBand: Reads a specific raster band from a file.
    - createRasterFromCopy: Creates a copy of an existing raster dataset with new data.
    - createRasterFromTemplate: Creates a new raster file from a template dataset with new data and a no-data value.
    - SaveIndexRaster: Saves a raster index to a specified output directory.

    Attributes:
    main_window (object): An instance of the main window or controller, used for status updates and file references.
    """

    def __init__(self, main_window):
        """
        Initializes the RasterUtils instance.

        Parameters:
        main_window (object): The main window instance that is used for displaying status messages and managing file references.
        """
        self.main_window = main_window

    def getRasterBand(self, fn, band=1, access=0):
        """
        Reads a specific raster band from a file.

        Parameters:
        fn (str): The file path to the raster dataset.
        band (int): The band number to read (default is 1).
        access (int): The access mode for opening the dataset (default is 0, read-only).

        Returns:
        numpy.ndarray: The data array of the specified raster band.
        
        Raises:
        RuntimeError: If the dataset cannot be opened.
        """
        ds = gdal.Open(fn)
        if ds is None:
            raise RuntimeError(f"Error opening Dataset: {fn}")
        return ds.GetRasterBand(band).ReadAsArray()

    def createRasterFromCopy(self, fn, ds, data, driverFmt="GTiff"):
        """
        Creates a copy of an existing raster dataset with new data.

        Parameters:
        fn (str): The file path where the new raster will be saved.
        ds (gdal.Dataset): The source raster dataset to copy.
        data (numpy.ndarray): The data array to write into the new raster.
        driverFmt (str): The GDAL driver format for the output raster (default is "GTiff").

        Notes:
        This method creates a copy of the source dataset and writes the provided data to it. 
        The original dataset and the output dataset are closed after the operation.
        
        Raises:
        RuntimeError: If the GDAL driver cannot be found.
        """
        driver = gdal.GetDriverByName(driverFmt)
        if driver is None:
            raise RuntimeError(f"GDAL driver not found: {driverFmt}")
        outds = driver.CreateCopy(fn, ds, strict=0)
        outds.GetRasterBand(1).WriteArray(data)
        ds = None
        outds = None

    def createRasterFromTemplate(self, fn, ds, data, ndv=-10000.0, driverFmt="GTiff"):
        """
        Creates a new raster file from a template dataset with specified data and no-data value.

        Parameters:
        fn (str): The file path where the new raster will be saved.
        ds (gdal.Dataset): The template dataset to use for creating the new raster.
        data (numpy.ndarray): The data array to write into the new raster.
        ndv (float): The no-data value to set in the new raster (default is -10000.0).
        driverFmt (str): The GDAL driver format for the output raster (default is "GTiff").

        Notes:
        This method creates a new raster dataset with the same spatial reference as the template 
        and writes the provided data to it. The output raster will have a specified no-data value.
        
        Raises:
        RuntimeError: If the GDAL driver cannot be found.
        """
        driver = gdal.GetDriverByName(driverFmt)
        if driver is None:
            raise RuntimeError(f"GDAL driver not found: {driverFmt}")
        outds = driver.Create(
            fn, xsize=ds.RasterXSize, ysize=ds.RasterYSize, bands=1, eType=gdal.GDT_Float32)
        outds.SetGeoTransform(ds.GetGeoTransform())
        outds.SetProjection(ds.GetProjection())
        outds.GetRasterBand(1).SetNoDataValue(ndv)
        outds.GetRasterBand(1).WriteArray(data)
        outds = None
        ds = None

    def SaveIndexRaster(self, folder, output, Index, Index_name='_.tif'):
        """
        Saves a raster index to a specified output directory.

        Parameters:
        folder (str): The folder path containing the input data.
        output (str): The output directory where the raster index will be saved.
        Index (numpy.ndarray): The index data array to save.
        Index_name (str): The filename suffix for the saved raster (default is '_.tif').

        Returns:
        str: The path of the saved raster.

        Notes:
        This method creates a directory within the output path based on the input folder name 
        and saves the raster index using the specified filename suffix.
        """
        dest_folder = os.path.join(output, os.path.split(folder)[1])
        os.makedirs(dest_folder, exist_ok=True)
        self.main_window.namefile = os.path.basename(folder) + Index_name
        outfn = os.path.join(dest_folder, self.main_window.namefile)
        self.createRasterFromTemplate(outfn, self.main_window.band_ref, Index)
        return outfn
