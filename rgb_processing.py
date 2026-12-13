#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug  7 19:24:38 2024

@author: jenn
"""

from matplotlib import colors
import numpy as np
from skimage import img_as_ubyte

class RGBProcessing:
    """
    A class for processing RGB images, including color space conversions, white balance correction, 
    and calculating specific color areas.

    This module provides methods for:
    - Converting RGB values to Hue, Saturation, and Value (HSV) color space.
    - Applying percentile-based white balance correction to an image.
    - Calculating the area of specific colors within the image, such as green and greener areas.

    Methods:
    - getHue: Converts RGB values to Hue, Saturation, and Value (HSV) color space.
    - percentile_whitebalance: Applies white balance correction to an image based on a given percentile value.
    - getGA: Computes the area of a specific hue range in the image, representing the "green" area.
    - getGGA: Computes the area of a specific hue range in the image, representing the "greener" area.
    
    Attributes:
    main_window (object): An instance of the main window or controller, used for managing application state.
    """

    def __init__(self, main_window):
        """
        Initializes the RGBProcessing instance.

        Parameters:
        main_window (object): The main window instance that is used for managing application state.
        """
        self.main_window = main_window

    def getHue(self, red, green, blue):
        """
        Converts RGB values to Hue, Saturation, and Value (HSV) color space.

        Parameters:
        red (int): The red component of the RGB color.
        green (int): The green component of the RGB color.
        blue (int): The blue component of the RGB color.

        Returns:
        tuple: A tuple containing the Hue (H), Saturation (S), and Value (V) in HSV color space.
        """
        red, green, blue = red/255.0, green/255.0, blue/255.0
        mAx = max(red, green, blue)
        mIn = min(red, green, blue)
        delta = mAx - mIn

        if mAx == mIn:
            h = 0
        elif mAx == red:
            h = 60 * (((green - blue) / delta) % 6)
        elif mAx == green:
            h = 60 * (((blue - red) / delta) + 2)
        elif mAx == blue:
            h = 60 * (((red - green) / delta) + 4)

        if mAx == 0:
            h = 0
            s = 0
        else:
            s = (delta / mAx)

        v = mAx * 255
        return h, s, v

    def percentile_whitebalance(self, image, percentile_value):
        """
        Applies white balance correction to an image based on a given percentile value.

        Parameters:
        image (numpy.ndarray): The input RGB image to be white-balanced.
        percentile_value (float): The percentile value used to normalize the image channels.

        Returns:
        numpy.ndarray: The white-balanced image.
        """
        import matplotlib.pyplot as plt  # only needed for this diagnostic plot

        fig, ax = plt.subplots(1, 2, figsize=(12, 6))
        for channel, color in enumerate('rgb'):
            channel_values = image[:, :, channel]
            value = np.percentile(channel_values, percentile_value)
            ax[0].step(np.arange(256),
                       np.bincount(channel_values.flatten(),
                                   minlength=256) * 1.0 / channel_values.size,
                       c=color)
            ax[0].set_xlim(0, 255)
            ax[0].axvline(value, ls='--', c=color)
            ax[0].text(value - 70, .01 + .012 * channel,
                       "{}_max_value = {}".format(color, value),
                       weight='bold', fontsize=10)
            ax[0].set_xlabel('channel value')
            ax[0].set_ylabel('fraction of pixels')
            ax[0].set_title('Histogram of colors in RGB channels')

            whitebalanced = img_as_ubyte(
                (image * 1.0 / np.percentile(image, percentile_value, axis=(0, 1))).clip(0, 1))
            ax[1].imshow(whitebalanced)
            ax[1].set_title('Whitebalanced Image')
            plt.imshow(whitebalanced)

        return whitebalanced

    @staticmethod
    def hue_fraction(image, min_deg, max_deg):
        """
        Fraction of pixels whose hue lies within [min_deg, max_deg] degrees.

        Parameters:
        image (array-like): RGB pixels with values 0-255, shaped (rows, cols, 3)
            or (n_pixels, 3). Pure black pixels (0, 0, 0) are treated as
            background/no-data and excluded from the count.

        Returns:
        float: Fraction (0-1) of valid pixels inside the hue range, or NaN if
        there are no valid pixels.
        """
        rgb = np.asarray(image, dtype=np.float64).reshape(-1, 3)
        rgb = rgb[np.any(rgb > 0, axis=1)]
        if rgb.size == 0:
            return float('nan')
        hsv = colors.rgb_to_hsv(np.clip(rgb / 255.0, 0, 1))
        hue = hsv[:, 0]
        inside = np.logical_and(hue >= min_deg / 360.0, hue <= max_deg / 360.0)
        return float(inside.sum()) / inside.size

    def getGA(self, image):
        """
        Computes the "Green Area" (GA): fraction of pixels with hue between 60 and 180 degrees.

        Parameters:
        image (array-like): RGB pixels (0-255), shaped (rows, cols, 3) or (n_pixels, 3).

        Returns:
        float: The fraction of the image area that falls within the "green" hue range.
        """
        return self.hue_fraction(image, 60, 180)

    def getGGA(self, image):
        """
        Computes the "Greener Area" (GGA): fraction of pixels with hue between 80 and 180 degrees.

        Parameters:
        image (array-like): RGB pixels (0-255), shaped (rows, cols, 3) or (n_pixels, 3).

        Returns:
        float: The fraction of the image area that falls within the "greener" hue range.
        """
        return self.hue_fraction(image, 80, 180)
