class Producto:
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_info(self):
        return f"Producto: {self.nombre} | Categoria: {self.categoria} | Precio: ${self.precio}"






