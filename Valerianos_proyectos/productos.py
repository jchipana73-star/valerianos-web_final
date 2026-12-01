class Producto:
    def __init__(self, codigo, nombre, precio, stock, imagen):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.imagen = imagen

    def mostrar_info(self):
        return f"[{self.codigo}] {self.nombre} - S/. {self.precio:.2f} (Stock: {self.stock})"