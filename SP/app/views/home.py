from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6 import uic
import sys
import os


# tao class de chua giao dien
class Home (QMainWindow):
     def __init__(self, root_ui_path):
        self.root_ui_path = root_ui_path
        self.ui = uic.loadUi(self.root_ui_path + "home.ui", self)
        self.setWindowTitle("home")