from todo import ToDo
from oppgave import Oppgave
from PySide6.QtWidgets import QMainWindow, QLabel, QPushButton, QListWidget, QLineEdit, QListWidgetItem
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To Do")

        self.resize(500, 600)

        #huskeliste: QLabel = overskrift, QLineEdit = tekstfelt, QListWidget = liste, QPushButton = knapp
        self.tekstfelt = QLineEdit(self)
        self.tekstfelt.setGeometry(20, 20, 250, 40)

        self.knapp = QPushButton("Legg til", self)
        self.knapp.setGeometry(285, 20, 80, 40)
        self.knapp.clicked.connect(self.legg_til)

        self.liste = QListWidget(self)
        self.liste.setGeometry(20, 70, 250, 400)
    
    def legg_til(self):
        item = QListWidgetItem(self.tekstfelt.text())

        item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
        item.setCheckState(Qt.Unchecked)

        self.liste.addItem(item)
        self.tekstfelt.clear()