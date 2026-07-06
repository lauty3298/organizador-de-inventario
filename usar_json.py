import json

ARCHIVO  = "productos.json"

def leer_json():

    with open(ARCHIVO, "r", encoding="UTF-8") as file:
        productos = json.load(file)

        return productos

def modificar_json(productos):

    with open(ARCHIVO, "w", encoding="UTF-8") as file:
        json.dump(productos, file, indent=4, ensure_ascii=False)

        return productos