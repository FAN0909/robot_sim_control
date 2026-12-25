# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QPlainTextEdit, QPushButton,
    QSizePolicy, QSlider, QSpacerItem, QStackedWidget,
    QTabWidget, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1157, 726)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.listWidget = QListWidget(self.centralwidget)
        QListWidgetItem(self.listWidget)
        QListWidgetItem(self.listWidget)
        self.listWidget.setObjectName(u"listWidget")
        self.listWidget.setMinimumSize(QSize(0, 0))
        self.listWidget.setMaximumSize(QSize(16777215, 16777215))

        self.horizontalLayout.addWidget(self.listWidget)

        self.stackedWidget = QStackedWidget(self.centralwidget)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.page_sim = QWidget()
        self.page_sim.setObjectName(u"page_sim")
        self.simulationLayout = QGridLayout(self.page_sim)
        self.simulationLayout.setObjectName(u"simulationLayout")
        self.widget_sim = QWidget(self.page_sim)
        self.widget_sim.setObjectName(u"widget_sim")

        self.simulationLayout.addWidget(self.widget_sim, 0, 0, 1, 1)

        self.jogPanel = QFrame(self.page_sim)
        self.jogPanel.setObjectName(u"jogPanel")
        self.jogLayout = QVBoxLayout(self.jogPanel)
        self.jogLayout.setSpacing(0)
        self.jogLayout.setObjectName(u"jogLayout")
        self.jogLayout.setContentsMargins(0, 0, 0, 0)
        self.jogTabs = QTabWidget(self.jogPanel)
        self.jogTabs.setObjectName(u"jogTabs")
        self.jogTabs.setMinimumSize(QSize(350, 0))
        self.jointTab = QWidget()
        self.jointTab.setObjectName(u"jointTab")
        self.jointControls = QVBoxLayout(self.jointTab)
        self.jointControls.setObjectName(u"jointControls")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label = QLabel(self.jointTab)
        self.label.setObjectName(u"label")

        self.horizontalLayout_2.addWidget(self.label)

        self.comboBox_control_id = QComboBox(self.jointTab)
        self.comboBox_control_id.setObjectName(u"comboBox_control_id")

        self.horizontalLayout_2.addWidget(self.comboBox_control_id)


        self.jointControls.addLayout(self.horizontalLayout_2)

        self.tabWidget = QTabWidget(self.jointTab)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.gridLayout_3 = QGridLayout(self.tab_2)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.jointGrid = QGridLayout()
        self.jointGrid.setObjectName(u"jointGrid")
        self.jointGrid.setVerticalSpacing(6)
        self.jointHeader = QLabel(self.tab_2)
        self.jointHeader.setObjectName(u"jointHeader")

        self.jointGrid.addWidget(self.jointHeader, 0, 0, 1, 1)

        self.positionHeader = QLabel(self.tab_2)
        self.positionHeader.setObjectName(u"positionHeader")

        self.jointGrid.addWidget(self.positionHeader, 0, 1, 1, 1)

        self.directionHeader = QLabel(self.tab_2)
        self.directionHeader.setObjectName(u"directionHeader")
        self.directionHeader.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.jointGrid.addWidget(self.directionHeader, 0, 2, 1, 2)

        self.joint1Name = QLabel(self.tab_2)
        self.joint1Name.setObjectName(u"joint1Name")

        self.jointGrid.addWidget(self.joint1Name, 1, 0, 1, 1)

        self.joint1Position = QLabel(self.tab_2)
        self.joint1Position.setObjectName(u"joint1Position")

        self.jointGrid.addWidget(self.joint1Position, 1, 1, 1, 1)

        self.joint1Minus = QPushButton(self.tab_2)
        self.joint1Minus.setObjectName(u"joint1Minus")

        self.jointGrid.addWidget(self.joint1Minus, 1, 2, 1, 1)

        self.joint1Plus = QPushButton(self.tab_2)
        self.joint1Plus.setObjectName(u"joint1Plus")

        self.jointGrid.addWidget(self.joint1Plus, 1, 3, 1, 1)

        self.joint1Divider = QFrame(self.tab_2)
        self.joint1Divider.setObjectName(u"joint1Divider")
        self.joint1Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint1Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint1Divider, 2, 0, 1, 4)

        self.joint2Name = QLabel(self.tab_2)
        self.joint2Name.setObjectName(u"joint2Name")

        self.jointGrid.addWidget(self.joint2Name, 3, 0, 1, 1)

        self.joint2Position = QLabel(self.tab_2)
        self.joint2Position.setObjectName(u"joint2Position")

        self.jointGrid.addWidget(self.joint2Position, 3, 1, 1, 1)

        self.joint2Minus = QPushButton(self.tab_2)
        self.joint2Minus.setObjectName(u"joint2Minus")

        self.jointGrid.addWidget(self.joint2Minus, 3, 2, 1, 1)

        self.joint2Plus = QPushButton(self.tab_2)
        self.joint2Plus.setObjectName(u"joint2Plus")

        self.jointGrid.addWidget(self.joint2Plus, 3, 3, 1, 1)

        self.joint2Divider = QFrame(self.tab_2)
        self.joint2Divider.setObjectName(u"joint2Divider")
        self.joint2Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint2Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint2Divider, 4, 0, 1, 4)

        self.joint3Name = QLabel(self.tab_2)
        self.joint3Name.setObjectName(u"joint3Name")

        self.jointGrid.addWidget(self.joint3Name, 5, 0, 1, 1)

        self.joint3Position = QLabel(self.tab_2)
        self.joint3Position.setObjectName(u"joint3Position")

        self.jointGrid.addWidget(self.joint3Position, 5, 1, 1, 1)

        self.joint3Minus = QPushButton(self.tab_2)
        self.joint3Minus.setObjectName(u"joint3Minus")

        self.jointGrid.addWidget(self.joint3Minus, 5, 2, 1, 1)

        self.joint3Plus = QPushButton(self.tab_2)
        self.joint3Plus.setObjectName(u"joint3Plus")

        self.jointGrid.addWidget(self.joint3Plus, 5, 3, 1, 1)

        self.joint3Divider = QFrame(self.tab_2)
        self.joint3Divider.setObjectName(u"joint3Divider")
        self.joint3Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint3Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint3Divider, 6, 0, 1, 4)

        self.joint4Name = QLabel(self.tab_2)
        self.joint4Name.setObjectName(u"joint4Name")

        self.jointGrid.addWidget(self.joint4Name, 7, 0, 1, 1)

        self.joint4Position = QLabel(self.tab_2)
        self.joint4Position.setObjectName(u"joint4Position")

        self.jointGrid.addWidget(self.joint4Position, 7, 1, 1, 1)

        self.joint4Minus = QPushButton(self.tab_2)
        self.joint4Minus.setObjectName(u"joint4Minus")

        self.jointGrid.addWidget(self.joint4Minus, 7, 2, 1, 1)

        self.joint4Plus = QPushButton(self.tab_2)
        self.joint4Plus.setObjectName(u"joint4Plus")

        self.jointGrid.addWidget(self.joint4Plus, 7, 3, 1, 1)

        self.joint4Divider = QFrame(self.tab_2)
        self.joint4Divider.setObjectName(u"joint4Divider")
        self.joint4Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint4Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint4Divider, 8, 0, 1, 4)

        self.joint5Name = QLabel(self.tab_2)
        self.joint5Name.setObjectName(u"joint5Name")

        self.jointGrid.addWidget(self.joint5Name, 9, 0, 1, 1)

        self.joint5Position = QLabel(self.tab_2)
        self.joint5Position.setObjectName(u"joint5Position")

        self.jointGrid.addWidget(self.joint5Position, 9, 1, 1, 1)

        self.joint5Minus = QPushButton(self.tab_2)
        self.joint5Minus.setObjectName(u"joint5Minus")

        self.jointGrid.addWidget(self.joint5Minus, 9, 2, 1, 1)

        self.joint5Plus = QPushButton(self.tab_2)
        self.joint5Plus.setObjectName(u"joint5Plus")

        self.jointGrid.addWidget(self.joint5Plus, 9, 3, 1, 1)

        self.joint5Divider = QFrame(self.tab_2)
        self.joint5Divider.setObjectName(u"joint5Divider")
        self.joint5Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint5Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint5Divider, 10, 0, 1, 4)

        self.joint6Name = QLabel(self.tab_2)
        self.joint6Name.setObjectName(u"joint6Name")

        self.jointGrid.addWidget(self.joint6Name, 11, 0, 1, 1)

        self.joint6Position = QLabel(self.tab_2)
        self.joint6Position.setObjectName(u"joint6Position")

        self.jointGrid.addWidget(self.joint6Position, 11, 1, 1, 1)

        self.joint6Minus = QPushButton(self.tab_2)
        self.joint6Minus.setObjectName(u"joint6Minus")

        self.jointGrid.addWidget(self.joint6Minus, 11, 2, 1, 1)

        self.joint6Plus = QPushButton(self.tab_2)
        self.joint6Plus.setObjectName(u"joint6Plus")

        self.jointGrid.addWidget(self.joint6Plus, 11, 3, 1, 1)

        self.joint6Divider = QFrame(self.tab_2)
        self.joint6Divider.setObjectName(u"joint6Divider")
        self.joint6Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint6Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint6Divider, 12, 0, 1, 4)

        self.jointGrid.setColumnStretch(0, 1)
        self.jointGrid.setColumnStretch(1, 1)
        self.jointGrid.setColumnStretch(2, 2)
        self.jointGrid.setColumnStretch(3, 2)

        self.gridLayout_3.addLayout(self.jointGrid, 0, 0, 1, 1)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_3.addItem(self.verticalSpacer, 1, 0, 1, 1)

        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.gridLayout_2 = QGridLayout(self.tab_3)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.cartesianGrid = QGridLayout()
        self.cartesianGrid.setObjectName(u"cartesianGrid")
        self.cartesianGrid.setVerticalSpacing(6)
        self.cartesianHeader = QLabel(self.tab_3)
        self.cartesianHeader.setObjectName(u"cartesianHeader")

        self.cartesianGrid.addWidget(self.cartesianHeader, 0, 0, 1, 1)

        self.cartesianPositionHeader = QLabel(self.tab_3)
        self.cartesianPositionHeader.setObjectName(u"cartesianPositionHeader")

        self.cartesianGrid.addWidget(self.cartesianPositionHeader, 0, 1, 1, 1)

        self.cartesianDirectionHeader = QLabel(self.tab_3)
        self.cartesianDirectionHeader.setObjectName(u"cartesianDirectionHeader")
        self.cartesianDirectionHeader.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.cartesianGrid.addWidget(self.cartesianDirectionHeader, 0, 2, 1, 2)

        self.cartesianXName = QLabel(self.tab_3)
        self.cartesianXName.setObjectName(u"cartesianXName")

        self.cartesianGrid.addWidget(self.cartesianXName, 1, 0, 1, 1)

        self.cartesianXPosition = QLabel(self.tab_3)
        self.cartesianXPosition.setObjectName(u"cartesianXPosition")

        self.cartesianGrid.addWidget(self.cartesianXPosition, 1, 1, 1, 1)

        self.cartesianXMinus = QPushButton(self.tab_3)
        self.cartesianXMinus.setObjectName(u"cartesianXMinus")

        self.cartesianGrid.addWidget(self.cartesianXMinus, 1, 2, 1, 1)

        self.cartesianXPlus = QPushButton(self.tab_3)
        self.cartesianXPlus.setObjectName(u"cartesianXPlus")

        self.cartesianGrid.addWidget(self.cartesianXPlus, 1, 3, 1, 1)

        self.cartesianXDivider = QFrame(self.tab_3)
        self.cartesianXDivider.setObjectName(u"cartesianXDivider")
        self.cartesianXDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianXDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianXDivider, 2, 0, 1, 4)

        self.cartesianYName = QLabel(self.tab_3)
        self.cartesianYName.setObjectName(u"cartesianYName")

        self.cartesianGrid.addWidget(self.cartesianYName, 3, 0, 1, 1)

        self.cartesianYPosition = QLabel(self.tab_3)
        self.cartesianYPosition.setObjectName(u"cartesianYPosition")

        self.cartesianGrid.addWidget(self.cartesianYPosition, 3, 1, 1, 1)

        self.cartesianYMinus = QPushButton(self.tab_3)
        self.cartesianYMinus.setObjectName(u"cartesianYMinus")

        self.cartesianGrid.addWidget(self.cartesianYMinus, 3, 2, 1, 1)

        self.cartesianYPlus = QPushButton(self.tab_3)
        self.cartesianYPlus.setObjectName(u"cartesianYPlus")

        self.cartesianGrid.addWidget(self.cartesianYPlus, 3, 3, 1, 1)

        self.cartesianYDivider = QFrame(self.tab_3)
        self.cartesianYDivider.setObjectName(u"cartesianYDivider")
        self.cartesianYDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianYDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianYDivider, 4, 0, 1, 4)

        self.cartesianZName = QLabel(self.tab_3)
        self.cartesianZName.setObjectName(u"cartesianZName")

        self.cartesianGrid.addWidget(self.cartesianZName, 5, 0, 1, 1)

        self.cartesianZPosition = QLabel(self.tab_3)
        self.cartesianZPosition.setObjectName(u"cartesianZPosition")

        self.cartesianGrid.addWidget(self.cartesianZPosition, 5, 1, 1, 1)

        self.cartesianZMinus = QPushButton(self.tab_3)
        self.cartesianZMinus.setObjectName(u"cartesianZMinus")

        self.cartesianGrid.addWidget(self.cartesianZMinus, 5, 2, 1, 1)

        self.cartesianZPlus = QPushButton(self.tab_3)
        self.cartesianZPlus.setObjectName(u"cartesianZPlus")

        self.cartesianGrid.addWidget(self.cartesianZPlus, 5, 3, 1, 1)

        self.cartesianZDivider = QFrame(self.tab_3)
        self.cartesianZDivider.setObjectName(u"cartesianZDivider")
        self.cartesianZDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianZDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianZDivider, 6, 0, 1, 4)

        self.cartesianRXName = QLabel(self.tab_3)
        self.cartesianRXName.setObjectName(u"cartesianRXName")

        self.cartesianGrid.addWidget(self.cartesianRXName, 7, 0, 1, 1)

        self.cartesianRXPosition = QLabel(self.tab_3)
        self.cartesianRXPosition.setObjectName(u"cartesianRXPosition")

        self.cartesianGrid.addWidget(self.cartesianRXPosition, 7, 1, 1, 1)

        self.cartesianRXMinus = QPushButton(self.tab_3)
        self.cartesianRXMinus.setObjectName(u"cartesianRXMinus")

        self.cartesianGrid.addWidget(self.cartesianRXMinus, 7, 2, 1, 1)

        self.cartesianRXPlus = QPushButton(self.tab_3)
        self.cartesianRXPlus.setObjectName(u"cartesianRXPlus")

        self.cartesianGrid.addWidget(self.cartesianRXPlus, 7, 3, 1, 1)

        self.cartesianRXDivider = QFrame(self.tab_3)
        self.cartesianRXDivider.setObjectName(u"cartesianRXDivider")
        self.cartesianRXDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRXDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRXDivider, 8, 0, 1, 4)

        self.cartesianRYName = QLabel(self.tab_3)
        self.cartesianRYName.setObjectName(u"cartesianRYName")

        self.cartesianGrid.addWidget(self.cartesianRYName, 9, 0, 1, 1)

        self.cartesianRYPosition = QLabel(self.tab_3)
        self.cartesianRYPosition.setObjectName(u"cartesianRYPosition")

        self.cartesianGrid.addWidget(self.cartesianRYPosition, 9, 1, 1, 1)

        self.cartesianRYMinus = QPushButton(self.tab_3)
        self.cartesianRYMinus.setObjectName(u"cartesianRYMinus")

        self.cartesianGrid.addWidget(self.cartesianRYMinus, 9, 2, 1, 1)

        self.cartesianRYPlus = QPushButton(self.tab_3)
        self.cartesianRYPlus.setObjectName(u"cartesianRYPlus")

        self.cartesianGrid.addWidget(self.cartesianRYPlus, 9, 3, 1, 1)

        self.cartesianRYDivider = QFrame(self.tab_3)
        self.cartesianRYDivider.setObjectName(u"cartesianRYDivider")
        self.cartesianRYDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRYDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRYDivider, 10, 0, 1, 4)

        self.cartesianRZName = QLabel(self.tab_3)
        self.cartesianRZName.setObjectName(u"cartesianRZName")

        self.cartesianGrid.addWidget(self.cartesianRZName, 11, 0, 1, 1)

        self.cartesianRZPosition = QLabel(self.tab_3)
        self.cartesianRZPosition.setObjectName(u"cartesianRZPosition")

        self.cartesianGrid.addWidget(self.cartesianRZPosition, 11, 1, 1, 1)

        self.cartesianRZMinus = QPushButton(self.tab_3)
        self.cartesianRZMinus.setObjectName(u"cartesianRZMinus")

        self.cartesianGrid.addWidget(self.cartesianRZMinus, 11, 2, 1, 1)

        self.cartesianRZPlus = QPushButton(self.tab_3)
        self.cartesianRZPlus.setObjectName(u"cartesianRZPlus")

        self.cartesianGrid.addWidget(self.cartesianRZPlus, 11, 3, 1, 1)

        self.cartesianRZDivider = QFrame(self.tab_3)
        self.cartesianRZDivider.setObjectName(u"cartesianRZDivider")
        self.cartesianRZDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRZDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRZDivider, 12, 0, 1, 4)

        self.cartesianGrid.setColumnStretch(0, 1)
        self.cartesianGrid.setColumnStretch(1, 1)
        self.cartesianGrid.setColumnStretch(2, 2)
        self.cartesianGrid.setColumnStretch(3, 2)

        self.gridLayout_2.addLayout(self.cartesianGrid, 0, 0, 1, 1)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.gridLayout_2.addItem(self.verticalSpacer_2, 1, 0, 1, 1)

        self.tabWidget.addTab(self.tab_3, "")

        self.jointControls.addWidget(self.tabWidget)

        self.jogTabs.addTab(self.jointTab, "")
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.pushButton_load_urdf = QPushButton(self.tab)
        self.pushButton_load_urdf.setObjectName(u"pushButton_load_urdf")
        self.pushButton_load_urdf.setGeometry(QRect(20, 40, 95, 25))
        self.lineEdit_urdf_path = QLineEdit(self.tab)
        self.lineEdit_urdf_path.setObjectName(u"lineEdit_urdf_path")
        self.lineEdit_urdf_path.setGeometry(QRect(150, 40, 113, 25))
        self.jogTabs.addTab(self.tab, "")

        self.jogLayout.addWidget(self.jogTabs)

        self.jogFooter = QWidget(self.jogPanel)
        self.jogFooter.setObjectName(u"jogFooter")
        self.jogFooterLayout = QVBoxLayout(self.jogFooter)
        self.jogFooterLayout.setObjectName(u"jogFooterLayout")
        self.jogFooterLayout.setContentsMargins(0, 0, 0, 0)
        self.speedRow = QHBoxLayout()
        self.speedRow.setObjectName(u"speedRow")
        self.speedTitle = QLabel(self.jogFooter)
        self.speedTitle.setObjectName(u"speedTitle")

        self.speedRow.addWidget(self.speedTitle)

        self.speedValue = QLabel(self.jogFooter)
        self.speedValue.setObjectName(u"speedValue")
        self.speedValue.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)

        self.speedRow.addWidget(self.speedValue)


        self.jogFooterLayout.addLayout(self.speedRow)

        self.speedSlider = QSlider(self.jogFooter)
        self.speedSlider.setObjectName(u"speedSlider")
        self.speedSlider.setMaximum(100)
        self.speedSlider.setValue(25)
        self.speedSlider.setOrientation(Qt.Orientation.Horizontal)

        self.jogFooterLayout.addWidget(self.speedSlider)

        self.modelNotice = QLabel(self.jogFooter)
        self.modelNotice.setObjectName(u"modelNotice")

        self.jogFooterLayout.addWidget(self.modelNotice)

        self.stopButton = QPushButton(self.jogFooter)
        self.stopButton.setObjectName(u"stopButton")

        self.jogFooterLayout.addWidget(self.stopButton)


        self.jogLayout.addWidget(self.jogFooter)


        self.simulationLayout.addWidget(self.jogPanel, 0, 1, 1, 1)

        self.logOutput = QPlainTextEdit(self.page_sim)
        self.logOutput.setObjectName(u"logOutput")
        self.logOutput.setMaximumSize(QSize(16777215, 110))
        self.logOutput.setReadOnly(True)

        self.simulationLayout.addWidget(self.logOutput, 1, 0, 1, 2)

        self.simulationLayout.setRowStretch(0, 1)
        self.simulationLayout.setColumnStretch(0, 1)
        self.stackedWidget.addWidget(self.page_sim)
        self.page_other = QWidget()
        self.page_other.setObjectName(u"page_other")
        self.label_2 = QLabel(self.page_other)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 20, 67, 17))
        self.stackedWidget.addWidget(self.page_other)

        self.horizontalLayout.addWidget(self.stackedWidget)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 7)

        self.gridLayout.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.listWidget.setCurrentRow(-1)
        self.stackedWidget.setCurrentIndex(0)
        self.jogTabs.setCurrentIndex(1)
        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))

        __sortingEnabled = self.listWidget.isSortingEnabled()
        self.listWidget.setSortingEnabled(False)
        ___qlistwidgetitem = self.listWidget.item(0)
        ___qlistwidgetitem.setText(QCoreApplication.translate("MainWindow", u"\u4eff\u771f", None))
        ___qlistwidgetitem1 = self.listWidget.item(1)
        ___qlistwidgetitem1.setText(QCoreApplication.translate("MainWindow", u"\u5176\u4ed6", None))
        self.listWidget.setSortingEnabled(__sortingEnabled)

        self.label.setText(QCoreApplication.translate("MainWindow", u"\u63a7\u5236\u5bf9\u8c61", None))
        self.jointHeader.setText(QCoreApplication.translate("MainWindow", u"\u5173\u8282", None))
        self.positionHeader.setText(QCoreApplication.translate("MainWindow", u"\u4f4d\u7f6e", None))
        self.directionHeader.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u52a8\u65b9\u5411", None))
        self.joint1Name.setText(QCoreApplication.translate("MainWindow", u"J1(\u00b0)", None))
        self.joint1Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint1Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint1Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint2Name.setText(QCoreApplication.translate("MainWindow", u"J2(\u00b0)", None))
        self.joint2Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint2Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint2Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint3Name.setText(QCoreApplication.translate("MainWindow", u"J3(\u00b0)", None))
        self.joint3Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint3Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint3Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint4Name.setText(QCoreApplication.translate("MainWindow", u"J4(\u00b0)", None))
        self.joint4Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint4Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint4Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint5Name.setText(QCoreApplication.translate("MainWindow", u"J5(\u00b0)", None))
        self.joint5Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint5Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint5Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint6Name.setText(QCoreApplication.translate("MainWindow", u"J6(\u00b0)", None))
        self.joint6Position.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.joint6Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint6Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("MainWindow", u"\u5173\u8282\u70b9\u52a8", None))
        self.cartesianHeader.setText(QCoreApplication.translate("MainWindow", u"\u8f74", None))
        self.cartesianPositionHeader.setText(QCoreApplication.translate("MainWindow", u"\u4f4d\u7f6e", None))
        self.cartesianDirectionHeader.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u52a8\u65b9\u5411", None))
        self.cartesianXName.setText(QCoreApplication.translate("MainWindow", u"X(mm)", None))
        self.cartesianXPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianXMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianXPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianYName.setText(QCoreApplication.translate("MainWindow", u"Y(mm)", None))
        self.cartesianYPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianYMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianYPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianZName.setText(QCoreApplication.translate("MainWindow", u"Z(mm)", None))
        self.cartesianZPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianZMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianZPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRXName.setText(QCoreApplication.translate("MainWindow", u"RX(\u00b0)", None))
        self.cartesianRXPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianRXMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRXPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRYName.setText(QCoreApplication.translate("MainWindow", u"RY(\u00b0)", None))
        self.cartesianRYPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianRYMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRYPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRZName.setText(QCoreApplication.translate("MainWindow", u"RZ(\u00b0)", None))
        self.cartesianRZPosition.setText(QCoreApplication.translate("MainWindow", u"0.0", None))
        self.cartesianRZMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRZPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("MainWindow", u"\u7b1b\u5361\u5c14\u70b9\u52a8", None))
        self.jogTabs.setTabText(self.jogTabs.indexOf(self.jointTab), QCoreApplication.translate("MainWindow", u"\u70b9\u52a8\u63a7\u5236", None))
        self.pushButton_load_urdf.setText(QCoreApplication.translate("MainWindow", u"\u52a0\u8f7durdf", None))
        self.jogTabs.setTabText(self.jogTabs.indexOf(self.tab), QCoreApplication.translate("MainWindow", u"\u6a21\u578b", None))
        self.speedTitle.setText(QCoreApplication.translate("MainWindow", u"\u901f\u5ea6\u500d\u7387", None))
        self.speedValue.setText(QCoreApplication.translate("MainWindow", u"25%", None))
        self.modelNotice.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u70b9\u52a8\u4ec5\u63a7\u5236\u4eff\u771f\u6a21\u578b R01", None))
        self.stopButton.setText(QCoreApplication.translate("MainWindow", u"\u25aa   \u505c\u6b62\u8fd0\u52a8", None))
        self.logOutput.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u8fd0\u884c\u65e5\u5fd7", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"other", None))
    # retranslateUi

