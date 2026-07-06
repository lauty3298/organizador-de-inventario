from añadir_producto import meter_producto
from ver_productos import ver

def menu_p():
    
    while True:

        opcion = int(Input(
            "1) ver productos"
            "2) añadir producto"
            "3) eliminar producto"
            "4) editar producto"
            "5) "
            "que deseas hacer?: "
            ))

        match opcion:
            case "1":
                ver()
            case "2":
                meter_producto()
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case _:
                pass