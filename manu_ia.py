import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
)

from añadir_producto import meter_producto
from ver_productos import ver


class MenuPrincipal(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Todo para el brujo")
        self.resize(400, 350)

        layout = QVBoxLayout()

        titulo = QLabel("¿Qué deseas hacer?")
        layout.addWidget(titulo)

        btn_ver = QPushButton("1) Ver productos")
        btn_ver.clicked.connect(ver)
        layout.addWidget(btn_ver)

        btn_agregar = QPushButton("2) Añadir producto")
        btn_agregar.clicked.connect(meter_producto)
        layout.addWidget(btn_agregar)

        btn_eliminar = QPushButton("3) Eliminar producto")
        btn_eliminar.clicked.connect(self.eliminar)
        layout.addWidget(btn_eliminar)

        btn_editar = QPushButton("4) Editar producto")
        btn_editar.clicked.connect(self.editar)
        layout.addWidget(btn_editar)

        btn_salir = QPushButton("5) Salir")
        btn_salir.clicked.connect(self.close)
        layout.addWidget(btn_salir)

        self.setLayout(layout)

    def eliminar(self):
        print("Todavía no implementado.")

    def editar(self):
        print("Todavía no implementado.")


app = QApplication(sys.argv)

ventana = MenuPrincipal()
ventana.show()

sys.exit(app.exec())