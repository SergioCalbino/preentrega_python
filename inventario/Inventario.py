# CLASE INVENTARIO CORREGIDA
from productos.Producto import Producto


class Inventario:

    def __init__(self):
        self.productos = []

    def agregar_producto(self, nombre, categoria, precio):
        nuevo = Producto(nombre, categoria, int(precio))
        self.productos.append(nuevo)
        print("Producto agregado correctamente.")

    def mostrar_productos(self):
        if not self.productos:
            print("No hay productos en el inventario para mostrar.")
            return

        print("\n--- INVENTARIO ---")
        for i, producto in enumerate(self.productos):
            # i + 1 es el número de posición legible (1, 2, 3...)
            print(f"{i + 1}. {producto.mostrar_info()}")

    def buscar_producto(self, nombre):
        if not self.productos:
            print("No hay productos en el inventario para buscar.")
            return

        resultados = []
        for producto in self.productos:
            if nombre.lower() in producto.nombre.lower():
                resultados.append(producto)

        if resultados:
            print(f"Se encontraron {len(resultados)} producto(s) con ese nombre:")
            for producto in resultados:
                print(f"- {producto.mostrar_info()}")
        else:
            print(f" Producto(s) con el nombre '{nombre}' no encontrado(s).")


    def eliminar_producto(self, indice):
        if not self.productos:
            print("No hay productos en el inventario para eliminar.")
            return

        indice_lista = indice - 1

        if 0 <= indice_lista < len(self.productos):
            producto_eliminado = self.productos.pop(indice_lista)
            print(f"Producto '{producto_eliminado.nombre}' eliminado correctamente (Posición {indice}).")
            return
        else:
            print(f"Error: El número de posición '{indice}' es inválido.")