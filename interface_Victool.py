# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'interface_Victool.ui'
#
# Created by: PyQt5 UI code generator 5.9.2
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(955, 858)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setStyleSheet("*{\n"
"    color: #000;\n"
"    border: none\n"
"\n"
"\n"
"}\n"
"\n"
"")
        self.centralwidget.setObjectName("centralwidget")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.leftMenu = QtWidgets.QWidget(self.centralwidget)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.leftMenu.sizePolicy().hasHeightForWidth())
        self.leftMenu.setSizePolicy(sizePolicy)
        self.leftMenu.setMinimumSize(QtCore.QSize(10, 0))
        self.leftMenu.setStyleSheet("#leftMenu{\n"
"background-color:rgb(0, 206, 0);\n"
"}")
        self.leftMenu.setObjectName("leftMenu")
        self.verticalLayout_6 = QtWidgets.QVBoxLayout(self.leftMenu)
        self.verticalLayout_6.setObjectName("verticalLayout_6")
        self.frame_5 = QtWidgets.QFrame(self.leftMenu)
        self.frame_5.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_5.setObjectName("frame_5")
        self.verticalLayout_7 = QtWidgets.QVBoxLayout(self.frame_5)
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_7.setSpacing(10)
        self.verticalLayout_7.setObjectName("verticalLayout_7")
        self.frame_6 = QtWidgets.QFrame(self.frame_5)
        self.frame_6.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_6.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_6.setObjectName("frame_6")
        self.verticalLayout_16 = QtWidgets.QVBoxLayout(self.frame_6)
        self.verticalLayout_16.setObjectName("verticalLayout_16")
        self.label_12 = QtWidgets.QLabel(self.frame_6)
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.label_12.setFont(font)
        self.label_12.setObjectName("label_12")
        self.verticalLayout_16.addWidget(self.label_12)
        self.groupBox_multi_2 = QtWidgets.QGroupBox(self.frame_6)
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.groupBox_multi_2.setFont(font)
        self.groupBox_multi_2.setStyleSheet("QGroupBox {\n"
"    border: 1px solid #30c132;  /* Blue border for the group box */\n"
"    border-radius: 15px;  /* Rounded corners */\n"
"    padding: 10px;  /* Padding inside the group box */\n"
"    background-color: #ffffff;  /* Light gray background for the group box */\n"
"} \n"
" ")
        self.groupBox_multi_2.setTitle("")
        self.groupBox_multi_2.setObjectName("groupBox_multi_2")
        self.verticalLayout_17 = QtWidgets.QVBoxLayout(self.groupBox_multi_2)
        self.verticalLayout_17.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_17.setObjectName("verticalLayout_17")
        self.listView = QtWidgets.QListView(self.groupBox_multi_2)
        self.listView.setStyleSheet("border-color: rgb(255, 255, 255);")
        self.listView.setObjectName("listView")
        self.verticalLayout_17.addWidget(self.listView)
        self.verticalLayout_16.addWidget(self.groupBox_multi_2)
        self.verticalLayout_7.addWidget(self.frame_6)
        self.frame_7 = QtWidgets.QFrame(self.frame_5)
        self.frame_7.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_7.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_7.setObjectName("frame_7")
        self.verticalLayout_5 = QtWidgets.QVBoxLayout(self.frame_7)
        self.verticalLayout_5.setSpacing(10)
        self.verticalLayout_5.setObjectName("verticalLayout_5")
        self.frame_8 = QtWidgets.QFrame(self.frame_7)
        self.frame_8.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_8.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_8.setObjectName("frame_8")
        self.verticalLayout_8 = QtWidgets.QVBoxLayout(self.frame_8)
        self.verticalLayout_8.setObjectName("verticalLayout_8")
        self.pushButton_4 = QtWidgets.QPushButton(self.frame_8)
        self.pushButton_4.setText("")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap(":/ico/imagen_logo/about-svgrepo-com.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.pushButton_4.setIcon(icon)
        self.pushButton_4.setIconSize(QtCore.QSize(50, 50))
        self.pushButton_4.setObjectName("pushButton_4")
        self.verticalLayout_8.addWidget(self.pushButton_4, 0, QtCore.Qt.AlignHCenter|QtCore.Qt.AlignBottom)
        self.verticalLayout_5.addWidget(self.frame_8)
        self.verticalLayout_7.addWidget(self.frame_7, 0, QtCore.Qt.AlignTop)
        self.verticalLayout_6.addWidget(self.frame_5)
        self.horizontalLayout.addWidget(self.leftMenu)
        self.mainBody = QtWidgets.QWidget(self.centralwidget)
        self.mainBody.setStyleSheet("QWidget{\n"
"background-color:rgb(255, 255, 255) ;\n"
"}")
        self.mainBody.setObjectName("mainBody")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.mainBody)
        self.verticalLayout.setObjectName("verticalLayout")
        self.headerFrame = QtWidgets.QWidget(self.mainBody)
        self.headerFrame.setObjectName("headerFrame")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.headerFrame)
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2.setSpacing(0)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.widget = QtWidgets.QWidget(self.headerFrame)
        self.widget.setObjectName("widget")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.widget)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.appHeader = QtWidgets.QLabel(self.widget)
        font = QtGui.QFont()
        font.setPointSize(18)
        font.setBold(True)
        font.setWeight(75)
        self.appHeader.setFont(font)
        self.appHeader.setStyleSheet("#appHeader{\n"
"color: #00b300\n"
"}")
        self.appHeader.setObjectName("appHeader")
        self.horizontalLayout_3.addWidget(self.appHeader)
        self.horizontalLayout_2.addWidget(self.widget, 0, QtCore.Qt.AlignLeft)
        self.widget_2 = QtWidgets.QWidget(self.headerFrame)
        self.widget_2.setObjectName("widget_2")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout(self.widget_2)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.horizontalLayout_2.addWidget(self.widget_2, 0, QtCore.Qt.AlignHCenter)
        self.widget_3 = QtWidgets.QWidget(self.headerFrame)
        self.widget_3.setObjectName("widget_3")
        self.horizontalLayout_6 = QtWidgets.QHBoxLayout(self.widget_3)
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName("horizontalLayout_6")
        self.accountBtn = QtWidgets.QPushButton(self.widget_3)
        self.accountBtn.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap(":/ico/imagen_logo/mail.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.accountBtn.setIcon(icon1)
        self.accountBtn.setIconSize(QtCore.QSize(24, 24))
        self.accountBtn.setObjectName("accountBtn")
        self.horizontalLayout_6.addWidget(self.accountBtn)
        self.horizontalLayout_2.addWidget(self.widget_3, 0, QtCore.Qt.AlignRight)
        self.verticalLayout.addWidget(self.headerFrame)
        self.cardsFrame = QtWidgets.QFrame(self.mainBody)
        self.cardsFrame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.cardsFrame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.cardsFrame.setObjectName("cardsFrame")
        self.horizontalLayout_7 = QtWidgets.QHBoxLayout(self.cardsFrame)
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_7.setSpacing(25)
        self.horizontalLayout_7.setObjectName("horizontalLayout_7")
        self.card1 = QtWidgets.QFrame(self.cardsFrame)
        self.card1.setMinimumSize(QtCore.QSize(160, 0))
        self.card1.setStyleSheet(" \n"
"background-color: #fefeff;")
        self.card1.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.card1.setFrameShadow(QtWidgets.QFrame.Raised)
        self.card1.setObjectName("card1")
        self.verticalLayout_2 = QtWidgets.QVBoxLayout(self.card1)
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName("verticalLayout_2")
        self.label = QtWidgets.QLabel(self.card1)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.label.sizePolicy().hasHeightForWidth())
        self.label.setSizePolicy(sizePolicy)
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.label.setFont(font)
        self.label.setObjectName("label")
        self.verticalLayout_2.addWidget(self.label)
        self.frame = QtWidgets.QFrame(self.card1)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy)
        self.frame.setToolTipDuration(-1)
        self.frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame.setObjectName("frame")
        self.verticalLayout_12 = QtWidgets.QVBoxLayout(self.frame)
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_12.setSpacing(10)
        self.verticalLayout_12.setObjectName("verticalLayout_12")
        self.groupBox_multi = QtWidgets.QGroupBox(self.frame)
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.groupBox_multi.setFont(font)
        self.groupBox_multi.setToolTipDuration(-18)
        self.groupBox_multi.setStyleSheet("QGroupBox {\n"
"    border: 1px solid #30c132;  /* Blue border for the group box */\n"
"    border-radius: 15px;  /* Rounded corners */\n"
"    padding: 10px;  /* Padding inside the group box */\n"
"    background-color: #ffffff;  /* Light gray background for the group box */\n"
"}\n"
"\n"
"/* Style for QCheckBox inside QGroupBox */\n"
"QGroupBox QCheckBox {\n"
"    color: #000000;  /* Text color of the checkbox (black) */\n"
"}\n"
"\n"
" QGroupBox QCheckBox::indicator:checked {\n"
"   background:  1px solid #30c132;\n"
"   border: 2px solid  rgb(232, 232, 232);\n"
"   border-radius: 6px;  /* Rounded corners */\n"
"   height: 15px;\n"
"    width: 15px;\n"
"}\n"
"\n"
" \n"
" \n"
"  \n"
"")
        self.groupBox_multi.setTitle("")
        self.groupBox_multi.setCheckable(False)
        self.groupBox_multi.setObjectName("groupBox_multi")
        self.gridLayout = QtWidgets.QGridLayout(self.groupBox_multi)
        self.gridLayout.setObjectName("gridLayout")
        self.All_Box_multi = QtWidgets.QCheckBox(self.groupBox_multi)
        self.All_Box_multi.setObjectName("All_Box_multi")
        self.gridLayout.addWidget(self.All_Box_multi, 0, 0, 1, 1)
        self.NDVI_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.NDVI_Box.setObjectName("NDVI_Box")
        self.gridLayout.addWidget(self.NDVI_Box, 1, 0, 1, 1)
        self.NDRE_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.NDRE_Box.setStyleSheet("QCheckBox::QLabel {color: red;}")
        self.NDRE_Box.setObjectName("NDRE_Box")
        self.gridLayout.addWidget(self.NDRE_Box, 1, 1, 1, 1)
        self.GNDVI_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.GNDVI_Box.setObjectName("GNDVI_Box")
        self.gridLayout.addWidget(self.GNDVI_Box, 2, 0, 1, 1)
        self.GVI_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.GVI_Box.setObjectName("GVI_Box")
        self.gridLayout.addWidget(self.GVI_Box, 2, 1, 1, 1)
        self.OSAVI_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.OSAVI_Box.setObjectName("OSAVI_Box")
        self.gridLayout.addWidget(self.OSAVI_Box, 3, 0, 1, 1)
        self.SAVI_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.SAVI_Box.setObjectName("SAVI_Box")
        self.gridLayout.addWidget(self.SAVI_Box, 3, 1, 1, 1)
        self.SR_Box = QtWidgets.QCheckBox(self.groupBox_multi)
        self.SR_Box.setObjectName("SR_Box")
        self.gridLayout.addWidget(self.SR_Box, 4, 0, 1, 1)
        self.Mean_multi = QtWidgets.QCheckBox(self.groupBox_multi)
        self.Mean_multi.setObjectName("Mean_multi")
        self.gridLayout.addWidget(self.Mean_multi, 4, 1, 1, 1)
        self.verticalLayout_12.addWidget(self.groupBox_multi)
        self.verticalLayout_2.addWidget(self.frame)
        self.horizontalLayout_7.addWidget(self.card1, 0, QtCore.Qt.AlignTop)
        self.card2 = QtWidgets.QFrame(self.cardsFrame)
        self.card2.setMinimumSize(QtCore.QSize(160, 0))
        self.card2.setStyleSheet("background-color:#fefeff;")
        self.card2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.card2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.card2.setObjectName("card2")
        self.verticalLayout_3 = QtWidgets.QVBoxLayout(self.card2)
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName("verticalLayout_3")
        self.label_3 = QtWidgets.QLabel(self.card2)
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.label_3.setFont(font)
        self.label_3.setObjectName("label_3")
        self.verticalLayout_3.addWidget(self.label_3, 0, QtCore.Qt.AlignTop)
        self.frame_2 = QtWidgets.QFrame(self.card2)
        self.frame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_2.setObjectName("frame_2")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.frame_2)
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_2.setSpacing(12)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.groupBox_RGB = QtWidgets.QGroupBox(self.frame_2)
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.groupBox_RGB.setFont(font)
        self.groupBox_RGB.setStyleSheet("QGroupBox {\n"
"    border: 1px solid #30c132;  /* Blue border for the group box */\n"
"    border-radius: 15px;  /* Rounded corners */\n"
"    padding: 10px;  /* Padding inside the group box */\n"
"    background-color: #ffffff;  /* Light gray background for the group box */\n"
"}\n"
"\n"
"/* Style for QCheckBox inside QGroupBox */\n"
"QGroupBox QCheckBox {\n"
"    color: #000000;  /* Text color of the checkbox (black) */\n"
"}\n"
"\n"
"\n"
"QGroupBox QCheckBox::indicator:checked {\n"
"   background:  1px solid #30c132;\n"
"   border: 2px solid  rgb(232, 232, 232);\n"
"   border-radius: 6px;  /* Rounded corners */\n"
"   height: 15px;\n"
"    width: 15px;\n"
"}\n"
"\n"
" \n"
" \n"
"\n"
" \n"
" \n"
"  \n"
"")
        self.groupBox_RGB.setTitle("")
        self.groupBox_RGB.setObjectName("groupBox_RGB")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.groupBox_RGB)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.checkBox_All_RGB = QtWidgets.QCheckBox(self.groupBox_RGB)
        self.checkBox_All_RGB.setObjectName("checkBox_All_RGB")
        self.gridLayout_3.addWidget(self.checkBox_All_RGB, 0, 0, 1, 1)
        self.GGA_Box = QtWidgets.QCheckBox(self.groupBox_RGB)
        self.GGA_Box.setObjectName("GGA_Box")
        self.gridLayout_3.addWidget(self.GGA_Box, 1, 0, 1, 1)
        self.GA_Box = QtWidgets.QCheckBox(self.groupBox_RGB)
        self.GA_Box.setObjectName("GA_Box")
        self.gridLayout_3.addWidget(self.GA_Box, 2, 0, 1, 1)
        self.EXG_Box = QtWidgets.QCheckBox(self.groupBox_RGB)
        self.EXG_Box.setObjectName("EXG_Box")
        self.gridLayout_3.addWidget(self.EXG_Box, 3, 0, 1, 1)
        self.gridLayout_2.addWidget(self.groupBox_RGB, 0, 0, 1, 1)
        self.verticalLayout_3.addWidget(self.frame_2)
        self.horizontalLayout_7.addWidget(self.card2, 0, QtCore.Qt.AlignTop)
        self.card3 = QtWidgets.QFrame(self.cardsFrame)
        self.card3.setMinimumSize(QtCore.QSize(160, 0))
        self.card3.setStyleSheet("background-color:#fefeff;")
        self.card3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.card3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.card3.setObjectName("card3")
        self.verticalLayout_10 = QtWidgets.QVBoxLayout(self.card3)
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName("verticalLayout_10")
        self.label_2 = QtWidgets.QLabel(self.card3)
        font = QtGui.QFont()
        font.setPointSize(15)
        font.setBold(True)
        font.setWeight(75)
        self.label_2.setFont(font)
        self.label_2.setObjectName("label_2")
        self.verticalLayout_10.addWidget(self.label_2, 0, QtCore.Qt.AlignTop)
        self.frame_4 = QtWidgets.QFrame(self.card3)
        self.frame_4.setStyleSheet("QFrame{\n"
"background-color: rgb(255, 255, 255);\n"
"border: 1px solid #30c132;\n"
"border-radius: 10px; \n"
"background-color: #ffffff;  }")
        self.frame_4.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QtWidgets.QFrame.Raised)
        self.frame_4.setObjectName("frame_4")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.frame_4)
        self.gridLayout_4.setVerticalSpacing(10)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.BatchradioButton_2 = QtWidgets.QRadioButton(self.frame_4)
        self.BatchradioButton_2.setStyleSheet("QRadioButton::indicator {\n"
"    border: 2px solid  rgb(232, 232, 232);\n"
"    height: 12px;\n"
"    width: 12px;\n"
"    border-radius: 8px;\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background:   \'#30c132\';\n"
"}\n"
"\n"
"")
        self.BatchradioButton_2.setObjectName("BatchradioButton_2")
        self.gridLayout_4.addWidget(self.BatchradioButton_2, 0, 0, 1, 1, QtCore.Qt.AlignTop)
        self.SingleradioButton_2 = QtWidgets.QRadioButton(self.frame_4)
        self.SingleradioButton_2.setStyleSheet("QRadioButton::indicator {\n"
"    border: 2px solid  rgb(232, 232, 232);\n"
"    height: 12px;\n"
"    width: 12px;\n"
"    border-radius: 8px;\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background:   \'#30c132\';\n"
"}\n"
"")
        self.SingleradioButton_2.setObjectName("SingleradioButton_2")
        self.gridLayout_4.addWidget(self.SingleradioButton_2, 1, 0, 1, 1, QtCore.Qt.AlignTop)
        self.SavePolygons_2 = QtWidgets.QRadioButton(self.frame_4)
        self.SavePolygons_2.setStyleSheet("QRadioButton::indicator {\n"
"    border: 2px solid  rgb(232, 232, 232);\n"
"    height: 12px;\n"
"    width: 12px;\n"
"    border-radius: 8px;\n"
"}\n"
"QRadioButton::indicator:checked {\n"
"    background:   \'#30c132\';\n"
"}\n"
"")
        self.SavePolygons_2.setObjectName("SavePolygons_2")
        self.gridLayout_4.addWidget(self.SavePolygons_2, 2, 0, 1, 1, QtCore.Qt.AlignTop)
        self.verticalLayout_10.addWidget(self.frame_4, 0, QtCore.Qt.AlignTop)
        self.horizontalLayout_7.addWidget(self.card3, 0, QtCore.Qt.AlignTop)
        self.verticalLayout.addWidget(self.cardsFrame)
        self.mainFrame = QtWidgets.QWidget(self.mainBody)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.mainFrame.sizePolicy().hasHeightForWidth())
        self.mainFrame.setSizePolicy(sizePolicy)
        self.mainFrame.setObjectName("mainFrame")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout(self.mainFrame)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.widget_4 = QtWidgets.QWidget(self.mainFrame)
        self.widget_4.setObjectName("widget_4")
        self.verticalLayout_9 = QtWidgets.QVBoxLayout(self.widget_4)
        self.verticalLayout_9.setObjectName("verticalLayout_9")
        self.searchFrame_2 = QtWidgets.QFrame(self.widget_4)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Minimum)
        sizePolicy.setHorizontalStretch(160)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.searchFrame_2.sizePolicy().hasHeightForWidth())
        self.searchFrame_2.setSizePolicy(sizePolicy)
        self.searchFrame_2.setMinimumSize(QtCore.QSize(160, 0))
        self.searchFrame_2.setStyleSheet("#searchFrame_2{\n"
"border-radius: 10px;\n"
"border: 2px solid #00b300\n"
"}")
        self.searchFrame_2.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.searchFrame_2.setFrameShadow(QtWidgets.QFrame.Raised)
        self.searchFrame_2.setObjectName("searchFrame_2")
        self.horizontalLayout_11 = QtWidgets.QHBoxLayout(self.searchFrame_2)
        self.horizontalLayout_11.setObjectName("horizontalLayout_11")
        self.label_11 = QtWidgets.QLabel(self.searchFrame_2)
        self.label_11.setMinimumSize(QtCore.QSize(40, 35))
        self.label_11.setMaximumSize(QtCore.QSize(40, 35))
        self.label_11.setText("")
        self.label_11.setPixmap(QtGui.QPixmap(":/ico/imagen_logo/photos-icon.png"))
        self.label_11.setScaledContents(True)
        self.label_11.setWordWrap(False)
        self.label_11.setOpenExternalLinks(False)
        self.label_11.setObjectName("label_11")
        self.horizontalLayout_11.addWidget(self.label_11)
        self.lineEdit = QtWidgets.QLineEdit(self.searchFrame_2)
        self.lineEdit.setStyleSheet("QLineEdit{\n"
"background: transparent;\n"
"border: none;\n"
"color: #000;\n"
"\n"
"}")
        self.lineEdit.setObjectName("lineEdit")
        self.horizontalLayout_11.addWidget(self.lineEdit)
        self.FolderPathButton = QtWidgets.QPushButton(self.searchFrame_2)
        self.FolderPathButton.setText("")
        icon2 = QtGui.QIcon()
        icon2.addPixmap(QtGui.QPixmap(":/ico/imagen_logo/search-folder-svgrepo-com.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        self.FolderPathButton.setIcon(icon2)
        self.FolderPathButton.setIconSize(QtCore.QSize(35, 35))
        self.FolderPathButton.setObjectName("FolderPathButton")
        self.horizontalLayout_11.addWidget(self.FolderPathButton)
        self.verticalLayout_9.addWidget(self.searchFrame_2)
        self.searchFrame_3 = QtWidgets.QFrame(self.widget_4)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(160)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.searchFrame_3.sizePolicy().hasHeightForWidth())
        self.searchFrame_3.setSizePolicy(sizePolicy)
        self.searchFrame_3.setMinimumSize(QtCore.QSize(160, 0))
        self.searchFrame_3.setStyleSheet("#searchFrame_3{\n"
"border-radius: 10px;\n"
"border: 2px solid #00b300\n"
"}")
        self.searchFrame_3.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.searchFrame_3.setFrameShadow(QtWidgets.QFrame.Raised)
        self.searchFrame_3.setObjectName("searchFrame_3")
        self.horizontalLayout_12 = QtWidgets.QHBoxLayout(self.searchFrame_3)
        self.horizontalLayout_12.setObjectName("horizontalLayout_12")
        self.label_13 = QtWidgets.QLabel(self.searchFrame_3)
        self.label_13.setMinimumSize(QtCore.QSize(40, 40))
        self.label_13.setMaximumSize(QtCore.QSize(40, 40))
        self.label_13.setText("")
        self.label_13.setPixmap(QtGui.QPixmap(":/ico/imagen_logo/shape-file-svgrepo-com.png"))
        self.label_13.setScaledContents(True)
        self.label_13.setObjectName("label_13")
        self.horizontalLayout_12.addWidget(self.label_13)
        self.lineEdit_2 = QtWidgets.QLineEdit(self.searchFrame_3)
        self.lineEdit_2.setStyleSheet("QLineEdit{\n"
"background: transparent;\n"
"border: none;\n"
"color: #000;\n"
"\n"
"}")
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.horizontalLayout_12.addWidget(self.lineEdit_2)
        self.shapeFileButton = QtWidgets.QPushButton(self.searchFrame_3)
        self.shapeFileButton.setText("")
        self.shapeFileButton.setIcon(icon2)
        self.shapeFileButton.setIconSize(QtCore.QSize(35, 35))
        self.shapeFileButton.setObjectName("shapeFileButton")
        self.horizontalLayout_12.addWidget(self.shapeFileButton)
        self.verticalLayout_9.addWidget(self.searchFrame_3)
        self.searchFrame_4 = QtWidgets.QFrame(self.widget_4)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(160)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.searchFrame_4.sizePolicy().hasHeightForWidth())
        self.searchFrame_4.setSizePolicy(sizePolicy)
        self.searchFrame_4.setMinimumSize(QtCore.QSize(160, 0))
        self.searchFrame_4.setStyleSheet("#searchFrame_4{\n"
"border-radius: 10px;\n"
"border: 2px solid #00b300\n"
"}")
        self.searchFrame_4.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.searchFrame_4.setFrameShadow(QtWidgets.QFrame.Raised)
        self.searchFrame_4.setObjectName("searchFrame_4")
        self.horizontalLayout_15 = QtWidgets.QHBoxLayout(self.searchFrame_4)
        self.horizontalLayout_15.setObjectName("horizontalLayout_15")
        self.label_14 = QtWidgets.QLabel(self.searchFrame_4)
        self.label_14.setMinimumSize(QtCore.QSize(40, 40))
        self.label_14.setMaximumSize(QtCore.QSize(40, 40))
        self.label_14.setText("")
        self.label_14.setPixmap(QtGui.QPixmap(":/ico/imagen_logo/save-file-icon.png"))
        self.label_14.setScaledContents(True)
        self.label_14.setObjectName("label_14")
        self.horizontalLayout_15.addWidget(self.label_14)
        self.lineEdit_3 = QtWidgets.QLineEdit(self.searchFrame_4)
        self.lineEdit_3.setStyleSheet("QLineEdit{\n"
"background: transparent;\n"
"border: none;\n"
"color: #000;\n"
"\n"
"}")
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.horizontalLayout_15.addWidget(self.lineEdit_3)
        self.outFolderButton = QtWidgets.QPushButton(self.searchFrame_4)
        self.outFolderButton.setText("")
        self.outFolderButton.setIcon(icon2)
        self.outFolderButton.setIconSize(QtCore.QSize(35, 35))
        self.outFolderButton.setObjectName("outFolderButton")
        self.horizontalLayout_15.addWidget(self.outFolderButton)
        self.verticalLayout_9.addWidget(self.searchFrame_4)
        self.horizontalLayout_5.addWidget(self.widget_4)
        self.verticalLayout.addWidget(self.mainFrame)
        self.widget_5 = QtWidgets.QWidget(self.mainBody)
        self.widget_5.setObjectName("widget_5")
        self.verticalLayout_14 = QtWidgets.QVBoxLayout(self.widget_5)
        self.verticalLayout_14.setObjectName("verticalLayout_14")
        self.pushButton = QtWidgets.QPushButton(self.widget_5)
        self.pushButton.setEnabled(True)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy)
        self.pushButton.setMinimumSize(QtCore.QSize(360, 110))
        self.pushButton.setMaximumSize(QtCore.QSize(360, 110))
        font = QtGui.QFont()
        font.setPointSize(23)
        font.setBold(True)
        font.setWeight(75)
        self.pushButton.setFont(font)
        self.pushButton.setStyleSheet("\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1,   stop:0 #30c132, stop:1 rgba(98, 211, 162, 255));\n"
"border: 3px solid;\n"
"color: #ffffff;\n"
"background-color: : #30c132;\n"
"border-color: #30c132;\n"
"}\n"
"QPushButton {\n"
"     background-color: #ffffff; \n"
"     border-radius: 45px;\n"
"     border: 3px solid;\n"
"     color: #30c132;\n"
"     border-color: #30c132;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    border-radius: 45px;\n"
"   background-color:  rgb(244, 244, 246);\n"
"   color: rgb(106, 108, 108);\n"
"   border: 3px solid;\n"
"   border-color: rgb(212, 212, 213);\n"
"   \n"
"}\n"
"\n"
"\n"
"\n"
"\n"
"\n"
"")
        self.pushButton.setObjectName("pushButton")
        self.verticalLayout_14.addWidget(self.pushButton)
        self.verticalLayout.addWidget(self.widget_5, 0, QtCore.Qt.AlignHCenter|QtCore.Qt.AlignTop)
        self.widget_6 = QtWidgets.QWidget(self.mainBody)
        self.widget_6.setObjectName("widget_6")
        self.horizontalLayout_8 = QtWidgets.QHBoxLayout(self.widget_6)
        self.horizontalLayout_8.setObjectName("horizontalLayout_8")
        self.progressBar = QtWidgets.QProgressBar(self.widget_6)
        self.progressBar.setEnabled(False)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.progressBar.sizePolicy().hasHeightForWidth())
        self.progressBar.setSizePolicy(sizePolicy)
        self.progressBar.setStyleSheet("QProgressBar::chunk {\n"
"    border-radius: 10px;\n"
"    background-color:  #30c132;\n"
"}\n"
"\n"
" ")
        self.progressBar.setMinimum(0)
        self.progressBar.setProperty("value", 0)
        self.progressBar.setTextVisible(False)
        self.progressBar.setInvertedAppearance(False)
        self.progressBar.setTextDirection(QtWidgets.QProgressBar.BottomToTop)
        self.progressBar.setObjectName("progressBar")
        self.horizontalLayout_8.addWidget(self.progressBar)
        self.verticalLayout.addWidget(self.widget_6, 0, QtCore.Qt.AlignTop)
        self.horizontalLayout.addWidget(self.mainBody)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusBar = QtWidgets.QStatusBar(MainWindow)
        self.statusBar.setObjectName("statusBar")
        MainWindow.setStatusBar(self.statusBar)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "MainWindow"))
        self.label_12.setText(_translate("MainWindow", "Folders  List"))
        self.appHeader.setText(_translate("MainWindow", "ViCTool 1.0"))
        self.label.setText(_translate("MainWindow", "Multispectral"))
        self.All_Box_multi.setText(_translate("MainWindow", "All "))
        self.NDVI_Box.setText(_translate("MainWindow", "NDVI"))
        self.NDRE_Box.setText(_translate("MainWindow", "NDRE"))
        self.GNDVI_Box.setText(_translate("MainWindow", "GNDVI"))
        self.GVI_Box.setText(_translate("MainWindow", "GVI"))
        self.OSAVI_Box.setText(_translate("MainWindow", "OSAVI"))
        self.SAVI_Box.setText(_translate("MainWindow", "SAVI"))
        self.SR_Box.setText(_translate("MainWindow", "SR"))
        self.Mean_multi.setText(_translate("MainWindow", "Bands"))
        self.label_3.setText(_translate("MainWindow", "RGB"))
        self.checkBox_All_RGB.setText(_translate("MainWindow", "All "))
        self.GGA_Box.setText(_translate("MainWindow", "GGA"))
        self.GA_Box.setText(_translate("MainWindow", "GA"))
        self.EXG_Box.setText(_translate("MainWindow", "EXG"))
        self.label_2.setText(_translate("MainWindow", "Process"))
        self.BatchradioButton_2.setText(_translate("MainWindow", " Batch Folders"))
        self.SingleradioButton_2.setText(_translate("MainWindow", " Single Folder"))
        self.SavePolygons_2.setText(_translate("MainWindow", " Save Polygons"))
        self.lineEdit.setPlaceholderText(_translate("MainWindow", "Image Folder(s) Path"))
        self.lineEdit_2.setPlaceholderText(_translate("MainWindow", "Shape File Path"))
        self.lineEdit_3.setPlaceholderText(_translate("MainWindow", "Results Folders Path"))
        self.pushButton.setText(_translate("MainWindow", "Start Computation!"))



if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec_())

