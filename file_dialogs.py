#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 7 19:22:11 2024

@author: jenn
"""

import glob
import os

from PyQt5.QtWidgets import QFileDialog
from PyQt5.QtGui import QStandardItem, QStandardItemModel


class FileDialogs:
    """
    A class to handle file dialogs and manage file paths for a PyQt5-based application.

    This class connects various UI elements like QLineEdit and QPushButton to functions
    that manage directory and file selection, and display the contents of a directory 
    in a QListView.
    
    Attributes
    ----------
    main_window : QMainWindow
        The main application window containing the UI elements.

    Methods
    -------
    __init__(main_window):
        Initializes the FileDialogs class with the main application window.
        
    display_directory_contents():
        Displays the contents of the selected directory in the QListView.
        
    set_result_folder():
        Sets the destination folder path from the input in lineEdit_3.
        
    set_shapefile():
        Sets the shapefile path from the input in lineEdit_2.
        
    browse_path():
        Opens a file dialog to select a directory and updates the QListView with its contents.
        
    pick_new_folder():
        Opens a file dialog to select a new directory and updates the QListView with its contents.
        
    pick_shape_file():
        Opens a file dialog to select a shapefile and updates lineEdit_2 with its path.
        
    pick_dest_folder():
        Opens a file dialog to select a destination folder and updates lineEdit_3 with its path.
    """

    def __init__(self, main_window):
        """
        Initializes the FileDialogs class.

        Parameters
        ----------
        main_window : QMainWindow
            The main application window containing the UI elements.
        """
        self.main_window = main_window
        self.main_window.lineEdit.returnPressed.connect(self.display_directory_contents)
        self.main_window.lineEdit_2.returnPressed.connect(self.set_shapefile)
        self.main_window.lineEdit_3.returnPressed.connect(self.set_result_folder)

    def display_directory_contents(self):
        """
        Displays the contents of the selected directory in the QListView.

        This method reads the directory path from lineEdit, retrieves all files in the 
        directory, and displays them in the QListView widget.
        """
        self.main_window.folder_path = self.main_window.lineEdit.text().strip()

        model = QStandardItemModel()
        self.main_window.listView.setModel(model)
        if not self.main_window.folder_path:
            return
        for file in sorted(glob.glob(os.path.join(self.main_window.folder_path, '*'))):
            item = QStandardItem(file)
            model.appendRow(item)

    def set_result_folder(self):
        """
        Sets the destination folder path from the input in lineEdit_3.

        This method reads the path from lineEdit_3 and assigns it to the dest_folder attribute
        of the main_window.
        """
        self.main_window.dest_folder = self.main_window.lineEdit_3.text().strip()
        if self.main_window.dest_folder:
            self.main_window.pushButton.setEnabled(True)

    def set_shapefile(self):
        """
        Sets the shapefile path from the input in lineEdit_2.

        This method reads the shapefile path from lineEdit_2 and assigns it to the shape_file
        attribute of the main_window.
        """
        self.main_window.shape_file = self.main_window.lineEdit_2.text().strip()

    def browse_path(self):
        """
        Opens a file dialog to select a directory and updates the QListView with its contents.
        Equivalent to `pick_new_folder`; kept for backwards compatibility.
        """
        self.pick_new_folder()

    def pick_new_folder(self):
        """
        Opens a file dialog to select the input directory and updates the QListView with its contents.

        If the dialog is cancelled, the previous selection is kept.
        """
        folder = QFileDialog.getExistingDirectory(self.main_window, "Select input folder")
        if not folder:
            return

        self.main_window.lineEdit.setText(folder)
        self.display_directory_contents()
        self.main_window.statusBar.showMessage(
            "Optionally select a shapefile to extract the mean value of each polygon"
        )

    def pick_shape_file(self):
        """
        Opens a file dialog to select a shapefile and updates lineEdit_2 with its path.

        If the dialog is cancelled, the previous selection is kept.
        """
        shape_file, _filter = QFileDialog.getOpenFileName(
            self.main_window, "Select shapefile", "",
            "Shapefiles (*.shp);;All files (*)"
        )
        if not shape_file:
            return

        self.main_window.shape_file = shape_file
        self.main_window.lineEdit_2.setText(shape_file)
        self.main_window.statusBar.showMessage("Please select an output folder")

    def pick_dest_folder(self):
        """
        Opens a file dialog to select a destination folder and updates lineEdit_3 with its path.

        If the dialog is cancelled, the previous selection is kept.
        """
        dest_folder = QFileDialog.getExistingDirectory(self.main_window, "Select output folder")
        if not dest_folder:
            return

        self.main_window.dest_folder = dest_folder
        self.main_window.lineEdit_3.setText(dest_folder)
        self.main_window.pushButton.setEnabled(True)
        self.main_window.statusBar.showMessage("Select the indices and press the process button")
