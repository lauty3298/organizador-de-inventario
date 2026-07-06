import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QVBoxLayout
)

app = QApplication(sys.argv)

ventana = QWidget()

layout = QVBoxLayout()

boton1 = QPushButton("Botón 1")
boton2 = QPushButton("Botón 2")
boton3 = QPushButton("Botón 3")

layout.addWidget(boton1)
layout.addWidget(boton2)
layout.addWidget(boton3)

ventana.setLayout(layout)

ventana.show()

sys.exit(app.exec())