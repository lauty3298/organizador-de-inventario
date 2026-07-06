import sys

from PyQt6.QtWidgets import (
    QApplication,
    QWidget, 
    QPushButton, 
    QLabel, 
    QLineEdit,
    QMessageBox
    )

def mostrar():
    print("aca toy")

app = QApplication(sys.argv) # se crea una app para que solo exista una

ventana = QWidget() # se crea una ventana normal
ventana.setWindowTitle("Interfaz de -Todo para el brujo- by JACKSPOCK")
ventana.resize(1000, 1000) # para modificar el tamaño de la ventana expresado con n , n sin ""

boton = QPushButton("inicio", ventana) #crea el boton
boton.move(100, 100) # ubica el boton en un lugar fijo

boton.clicked.connect(mostrar) # si apreta el boton ejecuta la accion de la funcion "mostrar", pero solo en la consola

texto = QLabel("empezamos?", ventana) # crea una etiqueta, osea un texto con el que no se interactua
texto.move(100, 60) # ubica la etiqueta

entrada = QLineEdit(ventana) # crea una caja de texto para que el usuario le escriba
entrada.move(300,100) # esto ubica la caja
entrada.resize(200, 30) # y esto le asigna un tamaño

QMessageBox.information( # muestra una ventana con un mesaje antes de iniciar la real
    ventana,
    "que me ves ramires?", # este es el titulo 
    "no fui io" # y este es el contenido
)

ventana.showMaximized() # muestra la ventana siempre al lado de sys.exit(app.exec()) (alternativa)--> ventana.show()  

sys.exit(app.exec()) # mantiene la ventana en un ciclo constante este siempre al final