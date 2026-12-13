# -*- coding: utf-8 -*-

# Form implementation generated from reading ui file 'about.ui'
#
# Created by: PyQt5 UI code generator 5.9.2
#
# WARNING! All changes made in this file will be lost!

from PyQt5 import QtCore, QtGui, QtWidgets

class Ui_segunda(object):
    def setupUi(self, segunda):
        segunda.setObjectName("segunda")
        segunda.resize(550, 350)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(segunda.sizePolicy().hasHeightForWidth())
        segunda.setSizePolicy(sizePolicy)
        segunda.setMinimumSize(QtCore.QSize(550, 300))
        segunda.setMaximumSize(QtCore.QSize(550, 300))
        segunda.setContextMenuPolicy(QtCore.Qt.NoContextMenu)
        segunda.setUnifiedTitleAndToolBarOnMac(False)
        self.centralwidget = QtWidgets.QWidget(segunda)
        self.centralwidget.setObjectName("centralwidget")
        self.About = QtWidgets.QWidget(self.centralwidget)
        self.About.setGeometry(QtCore.QRect(250, 0, 301, 411))
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Preferred, QtWidgets.QSizePolicy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.About.sizePolicy().hasHeightForWidth())
        self.About.setSizePolicy(sizePolicy)
        self.About.setMinimumSize(QtCore.QSize(10, 0))
        self.About.setStyleSheet("#leftMenu{\n"
"background-color:rgb(0, 206, 0);\n"
"}")
        self.About.setObjectName("About")
        self.horizontalLayout = QtWidgets.QHBoxLayout(self.About)
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout.setObjectName("horizontalLayout")
        self.mainBody = QtWidgets.QWidget(self.centralwidget)
        self.mainBody.setGeometry(QtCore.QRect(0, 0, 551, 301))
        self.mainBody.setStyleSheet("QWidget{\n"
"background-color:rgb(255, 255, 255) ;\n"
"}")
        self.mainBody.setObjectName("mainBody")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.mainBody)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.headerFrame = QtWidgets.QWidget(self.mainBody)
        self.headerFrame.setObjectName("headerFrame")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.headerFrame)
        self.horizontalLayout_2.setContentsMargins(12, 12, 30, 12)
        self.horizontalLayout_2.setSpacing(12)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.label_2 = QtWidgets.QLabel(self.headerFrame)
        self.label_2.setMaximumSize(QtCore.QSize(150, 150))
        self.label_2.setText("")
        self.label_2.setPixmap(QtGui.QPixmap("imagen_logo/ViCTool.png"))
        self.label_2.setScaledContents(True)
        self.label_2.setAlignment(QtCore.Qt.AlignCenter)
        self.label_2.setWordWrap(False)
        self.label_2.setObjectName("label_2")
        self.horizontalLayout_2.addWidget(self.label_2)
        self.widget = QtWidgets.QWidget(self.headerFrame)
        self.widget.setObjectName("widget")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.widget)
        self.horizontalLayout_3.setContentsMargins(0, 12, 12, 12)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.line = QtWidgets.QFrame(self.widget)
        font = QtGui.QFont()
        font.setBold(True)
        font.setWeight(75)
        self.line.setFont(font)
        self.line.setFrameShape(QtWidgets.QFrame.VLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")
        self.horizontalLayout_3.addWidget(self.line, 0, QtCore.Qt.AlignLeft)
        self.horizontalLayout_2.addWidget(self.widget, 0, QtCore.Qt.AlignLeft)
        self.label = QtWidgets.QLabel(self.headerFrame)
        self.label.setAlignment(QtCore.Qt.AlignJustify|QtCore.Qt.AlignVCenter)
        self.label.setWordWrap(True)
        self.label.setIndent(3)
        self.label.setObjectName("label")
        self.horizontalLayout_2.addWidget(self.label)
        self.verticalLayout.addWidget(self.headerFrame)
        segunda.setCentralWidget(self.centralwidget)

        self.retranslateUi(segunda)
        QtCore.QMetaObject.connectSlotsByName(segunda)

    def retranslateUi(self, segunda):
        _translate = QtCore.QCoreApplication.translate
        self.label.setText(_translate("segunda", "Created by Jenniffer Carolina Triana Martinez.\n"
"\n"
"Many thanks to the International Climate Fund from the Flemish Government, Belgium: Flanders Research Institute for Agriculture Fisheries and Food (ILVO); Corporación Colombiana de Investigación Agropecuaria–Agrosavia; and Universidad de Ibagué–Unibague, through the project “Rice remote monitoring: climate change resilience and agronomical management practices for regional adaptation, RiceClimaRemote”.  "))

import image

if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    segunda = QtWidgets.QMainWindow()
    ui = Ui_segunda()
    ui.setupUi(segunda)
    segunda.show()
    sys.exit(app.exec_())

