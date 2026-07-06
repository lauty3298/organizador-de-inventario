from usar_json import leer_json

def ver():

    productos = leer_json()

    print("-" * 20)

    for i in productos:

        print(
            f".nombre: {productos[i]["nombre"]}\n",
            f".tamaño: {productos[i]["tamaño"]}\n",
            f".precio: {productos[i]["precio"]}\n",
            f".stock: {productos[i]["stock"]}\n",
            "etiquetas: "
        )

        etiqueta = []
        etiqueta = productos[i]["etiqueta"]

        for j in range(len(productos[i]["etiqueta"])):
            print(f"{etiqueta[j]}")    

        print("-" * 20)

ver()