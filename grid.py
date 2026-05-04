from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout,QHBoxLayout, QGridLayout
import sys

app = QApplication(sys.argv)
window = QWidget()

window.setWindowTitle("this is grid")
window.resize(300,100)

grid_layout=QGridLayout()

grid_layout.addWidget(QPushButton("bt1"),0,0)
grid_layout.addWidget(QPushButton("bt2"),0,2)
grid_layout.addWidget(QPushButton("bt3"),1,1)

window.setLayout(grid_layout)
window.show()
sys.exit(app.exec_())



