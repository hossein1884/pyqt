import PyQt5 
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout,QHBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()
h_layout = QHBoxLayout()

h_layout.addWidget(QPushButton("one"))
h_layout.addWidget(QPushButton("two"))
h_layout.addWidget(QPushButton("three"))

window.setLayout(h_layout)

window.show()
sys.exit(app.exec_())

