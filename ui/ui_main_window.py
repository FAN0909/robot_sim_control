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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QListWidget, QListWidgetItem, QMainWindow,
    QMenuBar, QPushButton, QSizePolicy, QSlider,
    QStackedWidget, QStatusBar, QTabWidget, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1100, 680)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout = QHBoxLayout()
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
        self.simulationLayout = QHBoxLayout(self.page_sim)
        self.simulationLayout.setObjectName(u"simulationLayout")
        self.widget_sim = QWidget(self.page_sim)
        self.widget_sim.setObjectName(u"widget_sim")

        self.simulationLayout.addWidget(self.widget_sim)

        self.jogPanel = QFrame(self.page_sim)
        self.jogPanel.setObjectName(u"jogPanel")
        self.jogPanel.setMinimumWidth(324)
        self.jogLayout = QVBoxLayout(self.jogPanel)
        self.jogLayout.setObjectName(u"jogLayout")
        self.jogTabs = QTabWidget(self.jogPanel)
        self.jogTabs.setObjectName(u"jogTabs")
        self.jointTab = QWidget()
        self.jointTab.setObjectName(u"jointTab")
        self.jointControls = QVBoxLayout(self.jointTab)
        self.jointControls.setObjectName(u"jointControls")
        self.jointGrid = QGridLayout()
        self.jointGrid.setObjectName(u"jointGrid")
        self.jointGrid.setVerticalSpacing(6)
        self.jointHeader = QLabel(self.jointTab)
        self.jointHeader.setObjectName(u"jointHeader")

        self.jointGrid.addWidget(self.jointHeader, 0, 0, 1, 1)

        self.positionHeader = QLabel(self.jointTab)
        self.positionHeader.setObjectName(u"positionHeader")

        self.jointGrid.addWidget(self.positionHeader, 0, 1, 1, 1)

        self.directionHeader = QLabel(self.jointTab)
        self.directionHeader.setObjectName(u"directionHeader")
        self.directionHeader.setAlignment(Qt.AlignCenter)

        self.jointGrid.addWidget(self.directionHeader, 0, 2, 1, 2)

        self.joint1Name = QLabel(self.jointTab)
        self.joint1Name.setObjectName(u"joint1Name")

        self.jointGrid.addWidget(self.joint1Name, 1, 0, 1, 1)

        self.joint1Position = QLabel(self.jointTab)
        self.joint1Position.setObjectName(u"joint1Position")

        self.jointGrid.addWidget(self.joint1Position, 1, 1, 1, 1)

        self.joint1Minus = QPushButton(self.jointTab)
        self.joint1Minus.setObjectName(u"joint1Minus")

        self.jointGrid.addWidget(self.joint1Minus, 1, 2, 1, 1)

        self.joint1Plus = QPushButton(self.jointTab)
        self.joint1Plus.setObjectName(u"joint1Plus")

        self.jointGrid.addWidget(self.joint1Plus, 1, 3, 1, 1)

        self.joint1Divider = QFrame(self.jointTab)
        self.joint1Divider.setObjectName(u"joint1Divider")
        self.joint1Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint1Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint1Divider, 2, 0, 1, 4)

        self.joint2Name = QLabel(self.jointTab)
        self.joint2Name.setObjectName(u"joint2Name")

        self.jointGrid.addWidget(self.joint2Name, 3, 0, 1, 1)

        self.joint2Position = QLabel(self.jointTab)
        self.joint2Position.setObjectName(u"joint2Position")

        self.jointGrid.addWidget(self.joint2Position, 3, 1, 1, 1)

        self.joint2Minus = QPushButton(self.jointTab)
        self.joint2Minus.setObjectName(u"joint2Minus")

        self.jointGrid.addWidget(self.joint2Minus, 3, 2, 1, 1)

        self.joint2Plus = QPushButton(self.jointTab)
        self.joint2Plus.setObjectName(u"joint2Plus")

        self.jointGrid.addWidget(self.joint2Plus, 3, 3, 1, 1)

        self.joint2Divider = QFrame(self.jointTab)
        self.joint2Divider.setObjectName(u"joint2Divider")
        self.joint2Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint2Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint2Divider, 4, 0, 1, 4)

        self.joint3Name = QLabel(self.jointTab)
        self.joint3Name.setObjectName(u"joint3Name")

        self.jointGrid.addWidget(self.joint3Name, 5, 0, 1, 1)

        self.joint3Position = QLabel(self.jointTab)
        self.joint3Position.setObjectName(u"joint3Position")

        self.jointGrid.addWidget(self.joint3Position, 5, 1, 1, 1)

        self.joint3Minus = QPushButton(self.jointTab)
        self.joint3Minus.setObjectName(u"joint3Minus")

        self.jointGrid.addWidget(self.joint3Minus, 5, 2, 1, 1)

        self.joint3Plus = QPushButton(self.jointTab)
        self.joint3Plus.setObjectName(u"joint3Plus")

        self.jointGrid.addWidget(self.joint3Plus, 5, 3, 1, 1)

        self.joint3Divider = QFrame(self.jointTab)
        self.joint3Divider.setObjectName(u"joint3Divider")
        self.joint3Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint3Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint3Divider, 6, 0, 1, 4)

        self.joint4Name = QLabel(self.jointTab)
        self.joint4Name.setObjectName(u"joint4Name")

        self.jointGrid.addWidget(self.joint4Name, 7, 0, 1, 1)

        self.joint4Position = QLabel(self.jointTab)
        self.joint4Position.setObjectName(u"joint4Position")

        self.jointGrid.addWidget(self.joint4Position, 7, 1, 1, 1)

        self.joint4Minus = QPushButton(self.jointTab)
        self.joint4Minus.setObjectName(u"joint4Minus")

        self.jointGrid.addWidget(self.joint4Minus, 7, 2, 1, 1)

        self.joint4Plus = QPushButton(self.jointTab)
        self.joint4Plus.setObjectName(u"joint4Plus")

        self.jointGrid.addWidget(self.joint4Plus, 7, 3, 1, 1)

        self.joint4Divider = QFrame(self.jointTab)
        self.joint4Divider.setObjectName(u"joint4Divider")
        self.joint4Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint4Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint4Divider, 8, 0, 1, 4)

        self.joint5Name = QLabel(self.jointTab)
        self.joint5Name.setObjectName(u"joint5Name")

        self.jointGrid.addWidget(self.joint5Name, 9, 0, 1, 1)

        self.joint5Position = QLabel(self.jointTab)
        self.joint5Position.setObjectName(u"joint5Position")

        self.jointGrid.addWidget(self.joint5Position, 9, 1, 1, 1)

        self.joint5Minus = QPushButton(self.jointTab)
        self.joint5Minus.setObjectName(u"joint5Minus")

        self.jointGrid.addWidget(self.joint5Minus, 9, 2, 1, 1)

        self.joint5Plus = QPushButton(self.jointTab)
        self.joint5Plus.setObjectName(u"joint5Plus")

        self.jointGrid.addWidget(self.joint5Plus, 9, 3, 1, 1)

        self.joint5Divider = QFrame(self.jointTab)
        self.joint5Divider.setObjectName(u"joint5Divider")
        self.joint5Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint5Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint5Divider, 10, 0, 1, 4)

        self.joint6Name = QLabel(self.jointTab)
        self.joint6Name.setObjectName(u"joint6Name")

        self.jointGrid.addWidget(self.joint6Name, 11, 0, 1, 1)

        self.joint6Position = QLabel(self.jointTab)
        self.joint6Position.setObjectName(u"joint6Position")

        self.jointGrid.addWidget(self.joint6Position, 11, 1, 1, 1)

        self.joint6Minus = QPushButton(self.jointTab)
        self.joint6Minus.setObjectName(u"joint6Minus")

        self.jointGrid.addWidget(self.joint6Minus, 11, 2, 1, 1)

        self.joint6Plus = QPushButton(self.jointTab)
        self.joint6Plus.setObjectName(u"joint6Plus")

        self.jointGrid.addWidget(self.joint6Plus, 11, 3, 1, 1)

        self.joint6Divider = QFrame(self.jointTab)
        self.joint6Divider.setObjectName(u"joint6Divider")
        self.joint6Divider.setFrameShape(QFrame.Shape.HLine)
        self.joint6Divider.setFrameShadow(QFrame.Shadow.Sunken)

        self.jointGrid.addWidget(self.joint6Divider, 12, 0, 1, 4)

        self.jointGrid.setColumnStretch(0, 2)
        self.jointGrid.setColumnStretch(1, 3)
        self.jointGrid.setColumnStretch(2, 1)
        self.jointGrid.setColumnStretch(3, 1)

        self.jointControls.addLayout(self.jointGrid)

        self.jogTabs.addTab(self.jointTab, "")
        self.cartesianTab = QWidget()
        self.cartesianTab.setObjectName(u"cartesianTab")
        self.cartesianControls = QVBoxLayout(self.cartesianTab)
        self.cartesianControls.setObjectName(u"cartesianControls")
        self.cartesianGrid = QGridLayout()
        self.cartesianGrid.setObjectName(u"cartesianGrid")
        self.cartesianGrid.setVerticalSpacing(6)
        self.cartesianHeader = QLabel(self.cartesianTab)
        self.cartesianHeader.setObjectName(u"cartesianHeader")

        self.cartesianGrid.addWidget(self.cartesianHeader, 0, 0, 1, 1)

        self.cartesianPositionHeader = QLabel(self.cartesianTab)
        self.cartesianPositionHeader.setObjectName(u"cartesianPositionHeader")

        self.cartesianGrid.addWidget(self.cartesianPositionHeader, 0, 1, 1, 1)

        self.cartesianDirectionHeader = QLabel(self.cartesianTab)
        self.cartesianDirectionHeader.setObjectName(u"cartesianDirectionHeader")
        self.cartesianDirectionHeader.setAlignment(Qt.AlignCenter)

        self.cartesianGrid.addWidget(self.cartesianDirectionHeader, 0, 2, 1, 2)

        self.cartesianXName = QLabel(self.cartesianTab)
        self.cartesianXName.setObjectName(u"cartesianXName")

        self.cartesianGrid.addWidget(self.cartesianXName, 1, 0, 1, 1)

        self.cartesianXPosition = QLabel(self.cartesianTab)
        self.cartesianXPosition.setObjectName(u"cartesianXPosition")

        self.cartesianGrid.addWidget(self.cartesianXPosition, 1, 1, 1, 1)

        self.cartesianXMinus = QPushButton(self.cartesianTab)
        self.cartesianXMinus.setObjectName(u"cartesianXMinus")

        self.cartesianGrid.addWidget(self.cartesianXMinus, 1, 2, 1, 1)

        self.cartesianXPlus = QPushButton(self.cartesianTab)
        self.cartesianXPlus.setObjectName(u"cartesianXPlus")

        self.cartesianGrid.addWidget(self.cartesianXPlus, 1, 3, 1, 1)

        self.cartesianXDivider = QFrame(self.cartesianTab)
        self.cartesianXDivider.setObjectName(u"cartesianXDivider")
        self.cartesianXDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianXDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianXDivider, 2, 0, 1, 4)

        self.cartesianYName = QLabel(self.cartesianTab)
        self.cartesianYName.setObjectName(u"cartesianYName")

        self.cartesianGrid.addWidget(self.cartesianYName, 3, 0, 1, 1)

        self.cartesianYPosition = QLabel(self.cartesianTab)
        self.cartesianYPosition.setObjectName(u"cartesianYPosition")

        self.cartesianGrid.addWidget(self.cartesianYPosition, 3, 1, 1, 1)

        self.cartesianYMinus = QPushButton(self.cartesianTab)
        self.cartesianYMinus.setObjectName(u"cartesianYMinus")

        self.cartesianGrid.addWidget(self.cartesianYMinus, 3, 2, 1, 1)

        self.cartesianYPlus = QPushButton(self.cartesianTab)
        self.cartesianYPlus.setObjectName(u"cartesianYPlus")

        self.cartesianGrid.addWidget(self.cartesianYPlus, 3, 3, 1, 1)

        self.cartesianYDivider = QFrame(self.cartesianTab)
        self.cartesianYDivider.setObjectName(u"cartesianYDivider")
        self.cartesianYDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianYDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianYDivider, 4, 0, 1, 4)

        self.cartesianZName = QLabel(self.cartesianTab)
        self.cartesianZName.setObjectName(u"cartesianZName")

        self.cartesianGrid.addWidget(self.cartesianZName, 5, 0, 1, 1)

        self.cartesianZPosition = QLabel(self.cartesianTab)
        self.cartesianZPosition.setObjectName(u"cartesianZPosition")

        self.cartesianGrid.addWidget(self.cartesianZPosition, 5, 1, 1, 1)

        self.cartesianZMinus = QPushButton(self.cartesianTab)
        self.cartesianZMinus.setObjectName(u"cartesianZMinus")

        self.cartesianGrid.addWidget(self.cartesianZMinus, 5, 2, 1, 1)

        self.cartesianZPlus = QPushButton(self.cartesianTab)
        self.cartesianZPlus.setObjectName(u"cartesianZPlus")

        self.cartesianGrid.addWidget(self.cartesianZPlus, 5, 3, 1, 1)

        self.cartesianZDivider = QFrame(self.cartesianTab)
        self.cartesianZDivider.setObjectName(u"cartesianZDivider")
        self.cartesianZDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianZDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianZDivider, 6, 0, 1, 4)

        self.cartesianRXName = QLabel(self.cartesianTab)
        self.cartesianRXName.setObjectName(u"cartesianRXName")

        self.cartesianGrid.addWidget(self.cartesianRXName, 7, 0, 1, 1)

        self.cartesianRXPosition = QLabel(self.cartesianTab)
        self.cartesianRXPosition.setObjectName(u"cartesianRXPosition")

        self.cartesianGrid.addWidget(self.cartesianRXPosition, 7, 1, 1, 1)

        self.cartesianRXMinus = QPushButton(self.cartesianTab)
        self.cartesianRXMinus.setObjectName(u"cartesianRXMinus")

        self.cartesianGrid.addWidget(self.cartesianRXMinus, 7, 2, 1, 1)

        self.cartesianRXPlus = QPushButton(self.cartesianTab)
        self.cartesianRXPlus.setObjectName(u"cartesianRXPlus")

        self.cartesianGrid.addWidget(self.cartesianRXPlus, 7, 3, 1, 1)

        self.cartesianRXDivider = QFrame(self.cartesianTab)
        self.cartesianRXDivider.setObjectName(u"cartesianRXDivider")
        self.cartesianRXDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRXDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRXDivider, 8, 0, 1, 4)

        self.cartesianRYName = QLabel(self.cartesianTab)
        self.cartesianRYName.setObjectName(u"cartesianRYName")

        self.cartesianGrid.addWidget(self.cartesianRYName, 9, 0, 1, 1)

        self.cartesianRYPosition = QLabel(self.cartesianTab)
        self.cartesianRYPosition.setObjectName(u"cartesianRYPosition")

        self.cartesianGrid.addWidget(self.cartesianRYPosition, 9, 1, 1, 1)

        self.cartesianRYMinus = QPushButton(self.cartesianTab)
        self.cartesianRYMinus.setObjectName(u"cartesianRYMinus")

        self.cartesianGrid.addWidget(self.cartesianRYMinus, 9, 2, 1, 1)

        self.cartesianRYPlus = QPushButton(self.cartesianTab)
        self.cartesianRYPlus.setObjectName(u"cartesianRYPlus")

        self.cartesianGrid.addWidget(self.cartesianRYPlus, 9, 3, 1, 1)

        self.cartesianRYDivider = QFrame(self.cartesianTab)
        self.cartesianRYDivider.setObjectName(u"cartesianRYDivider")
        self.cartesianRYDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRYDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRYDivider, 10, 0, 1, 4)

        self.cartesianRZName = QLabel(self.cartesianTab)
        self.cartesianRZName.setObjectName(u"cartesianRZName")

        self.cartesianGrid.addWidget(self.cartesianRZName, 11, 0, 1, 1)

        self.cartesianRZPosition = QLabel(self.cartesianTab)
        self.cartesianRZPosition.setObjectName(u"cartesianRZPosition")

        self.cartesianGrid.addWidget(self.cartesianRZPosition, 11, 1, 1, 1)

        self.cartesianRZMinus = QPushButton(self.cartesianTab)
        self.cartesianRZMinus.setObjectName(u"cartesianRZMinus")

        self.cartesianGrid.addWidget(self.cartesianRZMinus, 11, 2, 1, 1)

        self.cartesianRZPlus = QPushButton(self.cartesianTab)
        self.cartesianRZPlus.setObjectName(u"cartesianRZPlus")

        self.cartesianGrid.addWidget(self.cartesianRZPlus, 11, 3, 1, 1)

        self.cartesianRZDivider = QFrame(self.cartesianTab)
        self.cartesianRZDivider.setObjectName(u"cartesianRZDivider")
        self.cartesianRZDivider.setFrameShape(QFrame.Shape.HLine)
        self.cartesianRZDivider.setFrameShadow(QFrame.Shadow.Sunken)

        self.cartesianGrid.addWidget(self.cartesianRZDivider, 12, 0, 1, 4)

        self.cartesianGrid.setColumnStretch(0, 2)
        self.cartesianGrid.setColumnStretch(1, 3)
        self.cartesianGrid.setColumnStretch(2, 1)
        self.cartesianGrid.setColumnStretch(3, 1)

        self.cartesianControls.addLayout(self.cartesianGrid)

        self.jogTabs.addTab(self.cartesianTab, "")

        self.jogLayout.addWidget(self.jogTabs)

        self.speedRow = QHBoxLayout()
        self.speedRow.setObjectName(u"speedRow")
        self.speedTitle = QLabel(self.jogPanel)
        self.speedTitle.setObjectName(u"speedTitle")

        self.speedRow.addWidget(self.speedTitle)

        self.speedValue = QLabel(self.jogPanel)
        self.speedValue.setObjectName(u"speedValue")
        self.speedValue.setAlignment(Qt.AlignRight|Qt.AlignVCenter)

        self.speedRow.addWidget(self.speedValue)


        self.jogLayout.addLayout(self.speedRow)

        self.speedSlider = QSlider(self.jogPanel)
        self.speedSlider.setObjectName(u"speedSlider")
        self.speedSlider.setMaximum(100)
        self.speedSlider.setValue(25)
        self.speedSlider.setOrientation(Qt.Horizontal)

        self.jogLayout.addWidget(self.speedSlider)

        self.modelNotice = QLabel(self.jogPanel)
        self.modelNotice.setObjectName(u"modelNotice")

        self.jogLayout.addWidget(self.modelNotice)

        self.stopButton = QPushButton(self.jogPanel)
        self.stopButton.setObjectName(u"stopButton")

        self.jogLayout.addWidget(self.stopButton)


        self.simulationLayout.addWidget(self.jogPanel)

        self.simulationLayout.setStretch(0, 1)
        self.stackedWidget.addWidget(self.page_sim)
        self.page_other = QWidget()
        self.page_other.setObjectName(u"page_other")
        self.label_2 = QLabel(self.page_other)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(70, 20, 67, 17))
        self.stackedWidget.addWidget(self.page_other)

        self.horizontalLayout.addWidget(self.stackedWidget)

        self.horizontalLayout.setStretch(0, 1)
        self.horizontalLayout.setStretch(1, 6)

        self.gridLayout.addLayout(self.horizontalLayout, 0, 0, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.listWidget.setCurrentRow(-1)
        self.stackedWidget.setCurrentIndex(0)
        self.jogTabs.setCurrentIndex(0)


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

        self.jogPanel.setStyleSheet(QCoreApplication.translate("MainWindow", u"QFrame#jogPanel, QTabWidget::pane, QWidget#jointTab, QWidget#cartesianTab { background: white; border: none; }\n"
"QFrame#jogPanel QLabel { color: #203448; font-size: 15px; }\n"
"QTabBar::tab { background: white; color: #687d90; padding: 10px 15px; border-bottom: 1px solid #d7e1e9; font-size: 16px; }\n"
"QTabBar::tab:selected { color: #1769d5; border-bottom: 3px solid #1769d5; font-weight: bold; }\n"
"QFrame#jogPanel QPushButton { background: #eaf1f6; border: none; color: #203448; font-size: 19px; font-weight: bold; min-height: 30px; min-width: 38px; }\n"
"QFrame#jogPanel QLabel[role=\"header\"] { color: #6e8193; font-size: 13px; }\n"
"QFrame#jogPanel QLabel[role=\"bold\"] { font-weight: bold; }\n"
"QFrame#jogPanel QLabel#speedValue, QFrame#jogPanel QLabel#modelNotice { color: #1769d5; }\n"
"QFrame#jogPanel QFrame[frameShape=\"4\"] { color: #e2eaf0; }\n"
"QSlider::groove:horizontal { height: 4px; background: #d6e1e9; }\n"
"QSlider::sub-page:horizontal, QSlider::handle:horizontal { background: #1769d5; }\n"
"QS"
                        "lider::handle:horizontal { width: 14px; margin: -5px 0; border-radius: 7px; }\n"
"QFrame#jogPanel QPushButton#stopButton { background: #f9e9e9; color: #aa3838; font-size: 16px; min-height: 39px; }", None))
        self.jointHeader.setText(QCoreApplication.translate("MainWindow", u"\u5173\u8282", None))
        self.jointHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.positionHeader.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u4f4d\u7f6e", None))
        self.positionHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.directionHeader.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u52a8\u65b9\u5411", None))
        self.directionHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.joint1Name.setText(QCoreApplication.translate("MainWindow", u"J1", None))
        self.joint1Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint1Position.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.joint1Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint1Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint2Name.setText(QCoreApplication.translate("MainWindow", u"J2", None))
        self.joint2Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint2Position.setText(QCoreApplication.translate("MainWindow", u"\u221235.0\u00b0", None))
        self.joint2Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint2Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint3Name.setText(QCoreApplication.translate("MainWindow", u"J3", None))
        self.joint3Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint3Position.setText(QCoreApplication.translate("MainWindow", u"+62.0\u00b0", None))
        self.joint3Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint3Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint4Name.setText(QCoreApplication.translate("MainWindow", u"J4", None))
        self.joint4Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint4Position.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.joint4Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint4Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint5Name.setText(QCoreApplication.translate("MainWindow", u"J5", None))
        self.joint5Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint5Position.setText(QCoreApplication.translate("MainWindow", u"+28.0\u00b0", None))
        self.joint5Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint5Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.joint6Name.setText(QCoreApplication.translate("MainWindow", u"J6", None))
        self.joint6Name.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.joint6Position.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.joint6Minus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.joint6Plus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.jogTabs.setTabText(self.jogTabs.indexOf(self.jointTab), QCoreApplication.translate("MainWindow", u"\u5173\u8282\u70b9\u52a8", None))
        self.cartesianHeader.setText(QCoreApplication.translate("MainWindow", u"\u5750\u6807\u8f74", None))
        self.cartesianHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.cartesianPositionHeader.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u4f4d\u7f6e", None))
        self.cartesianPositionHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.cartesianDirectionHeader.setText(QCoreApplication.translate("MainWindow", u"\u70b9\u52a8\u65b9\u5411", None))
        self.cartesianDirectionHeader.setProperty(u"role", QCoreApplication.translate("MainWindow", u"header", None))
        self.cartesianXName.setText(QCoreApplication.translate("MainWindow", u"X", None))
        self.cartesianXName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianXPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianXMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianXPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianYName.setText(QCoreApplication.translate("MainWindow", u"Y", None))
        self.cartesianYName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianYPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianYMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianYPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianZName.setText(QCoreApplication.translate("MainWindow", u"Z", None))
        self.cartesianZName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianZPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianZMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianZPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRXName.setText(QCoreApplication.translate("MainWindow", u"RX", None))
        self.cartesianRXName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianRXPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianRXMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRXPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRYName.setText(QCoreApplication.translate("MainWindow", u"RY", None))
        self.cartesianRYName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianRYPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianRYMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRYPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.cartesianRZName.setText(QCoreApplication.translate("MainWindow", u"RZ", None))
        self.cartesianRZName.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.cartesianRZPosition.setText(QCoreApplication.translate("MainWindow", u"+0.0\u00b0", None))
        self.cartesianRZMinus.setText(QCoreApplication.translate("MainWindow", u"\u2212", None))
        self.cartesianRZPlus.setText(QCoreApplication.translate("MainWindow", u"+", None))
        self.jogTabs.setTabText(self.jogTabs.indexOf(self.cartesianTab), QCoreApplication.translate("MainWindow", u"\u7b1b\u5361\u5c14\u70b9\u52a8", None))
        self.speedTitle.setText(QCoreApplication.translate("MainWindow", u"\u901f\u5ea6\u500d\u7387", None))
        self.speedTitle.setProperty(u"role", QCoreApplication.translate("MainWindow", u"bold", None))
        self.speedValue.setText(QCoreApplication.translate("MainWindow", u"25%", None))
        self.modelNotice.setText(QCoreApplication.translate("MainWindow", u"\u5f53\u524d\u70b9\u52a8\u4ec5\u63a7\u5236\u4eff\u771f\u6a21\u578b R01", None))
        self.stopButton.setText(QCoreApplication.translate("MainWindow", u"\u25aa   \u505c\u6b62\u8fd0\u52a8", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"other", None))
    # retranslateUi

