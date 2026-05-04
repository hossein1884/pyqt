from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout,QHBoxLayout
import sys

app = QApplication(sys.argv)
window = QWidget()





v_layout = QVBoxLayout()

v_layout.addWidget(QPushButton("Button 1"))
v_layout.addWidget(QPushButton("Button 2"))
v_layout.addWidget(QPushButton("Button 3"))

window.setLayout(v_layout)

window.show()
sys.exit(app.exec_())