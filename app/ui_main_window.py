# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.7.2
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

from app.loop_slider import LoopSlider

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(680, 680)
        MainWindow.setMinimumSize(QSize(680, 680))
        MainWindow.setMaximumSize(QSize(680, 680))
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.top_bar = QHBoxLayout()
        self.top_bar.setSpacing(8)
        self.top_bar.setObjectName(u"top_bar")
        self.on_air_sign = QLabel(self.centralwidget)
        self.on_air_sign.setObjectName(u"on_air_sign")
        self.on_air_sign.setMinimumSize(QSize(128, 64))
        self.on_air_sign.setMaximumSize(QSize(128, 64))
        self.on_air_sign.setAlignment(Qt.AlignCenter)

        self.top_bar.addWidget(self.on_air_sign)

        self.horizontalSpacer = QSpacerItem(512, 8, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.top_bar.addItem(self.horizontalSpacer)


        self.verticalLayout.addLayout(self.top_bar)

        self.center_row = QHBoxLayout()
        self.center_row.setSpacing(8)
        self.center_row.setObjectName(u"center_row")
        self.center_row.setContentsMargins(-1, 80, -1, 80)
        self.horizontalSpacer_3 = QSpacerItem(80, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.center_row.addItem(self.horizontalSpacer_3)

        self.center_display = QLabel(self.centralwidget)
        self.center_display.setObjectName(u"center_display")
        self.center_display.setMinimumSize(QSize(480, 240))
        self.center_display.setMaximumSize(QSize(480, 240))
        self.center_display.setAlignment(Qt.AlignCenter)

        self.center_row.addWidget(self.center_display)

        self.horizontalSpacer_2 = QSpacerItem(80, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.center_row.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.center_row)

        self.track_row = QHBoxLayout()
        self.track_row.setSpacing(8)
        self.track_row.setObjectName(u"track_row")
        self.horizontalSpacer_5 = QSpacerItem(10, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.track_row.addItem(self.horizontalSpacer_5)

        self.track_slider = LoopSlider(self.centralwidget)
        self.track_slider.setObjectName(u"track_slider")
        self.track_slider.setMinimumSize(QSize(640, 32))
        self.track_slider.setMaximumSize(QSize(640, 32))
        self.track_slider.setMaximum(1000)
        self.track_slider.setOrientation(Qt.Horizontal)

        self.track_row.addWidget(self.track_slider)

        self.horizontalSpacer_4 = QSpacerItem(10, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.track_row.addItem(self.horizontalSpacer_4)


        self.verticalLayout.addLayout(self.track_row)

        self.control_buttons = QHBoxLayout()
        self.control_buttons.setSpacing(16)
        self.control_buttons.setObjectName(u"control_buttons")
        self.load_btn = QPushButton(self.centralwidget)
        self.load_btn.setObjectName(u"load_btn")
        self.load_btn.setMinimumSize(QSize(80, 80))
        self.load_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.load_btn)

        self.track_back_btn = QPushButton(self.centralwidget)
        self.track_back_btn.setObjectName(u"track_back_btn")
        self.track_back_btn.setMinimumSize(QSize(80, 80))
        self.track_back_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.track_back_btn)

        self.back_btn = QPushButton(self.centralwidget)
        self.back_btn.setObjectName(u"back_btn")
        self.back_btn.setMinimumSize(QSize(80, 80))
        self.back_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.back_btn)

        self.play_pause_btn = QPushButton(self.centralwidget)
        self.play_pause_btn.setObjectName(u"play_pause_btn")
        self.play_pause_btn.setMinimumSize(QSize(80, 80))
        self.play_pause_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.play_pause_btn)

        self.forward_btn = QPushButton(self.centralwidget)
        self.forward_btn.setObjectName(u"forward_btn")
        self.forward_btn.setMinimumSize(QSize(80, 80))
        self.forward_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.forward_btn)

        self.track_forward_btn = QPushButton(self.centralwidget)
        self.track_forward_btn.setObjectName(u"track_forward_btn")
        self.track_forward_btn.setMinimumSize(QSize(80, 80))
        self.track_forward_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.track_forward_btn)

        self.loop_btn = QPushButton(self.centralwidget)
        self.loop_btn.setObjectName(u"loop_btn")
        self.loop_btn.setMinimumSize(QSize(80, 80))
        self.loop_btn.setMaximumSize(QSize(80, 80))

        self.control_buttons.addWidget(self.loop_btn)


        self.verticalLayout.addLayout(self.control_buttons)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.on_air_sign.setText("")
        self.center_display.setText("")
        self.load_btn.setText("")
        self.track_back_btn.setText("")
        self.back_btn.setText("")
        self.play_pause_btn.setText("")
        self.forward_btn.setText("")
        self.track_forward_btn.setText("")
        self.loop_btn.setText("")
    # retranslateUi

