from usar_json import leer_json, modificar_json

def meter_producto():

    productos = leer_json()

    añadir = 1

    if añadir in productos:
        print("el producto ya existe. \n "
        "queres modificarlo? (y/n)")

    else:

        for i in productos:
            if int(i) >= añadir:
                
                añadir = int(i) + 1

        productos[añadir] = {
            "nombre": input("Nombre: "),
            "tamaño": input("tamaño: "),
            "precio": float(input("precio: ")),
            "stock": int(input("stock: "))
        }

        print(
            "ahora necesito almenos una etiqueta. (esto servira para filtrar despues)"
            "\nsi queres parar solo apreta enter..."
            )

        etiqueta = []

        while True:
            etiquetas = input(": ")

            if etiquetas == "":
                break
            else:
                etiqueta.append(etiquetas)


        
        productos[añadir]["etiqueta"] = etiqueta

        modificar_json(productos)

        print("producto agregado correctamente.\n")
        print("-" * 15)


meter_producto()
