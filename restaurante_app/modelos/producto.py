class Producto:

    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock  # cantidad de unidades que quedan

    # Indica si todavía quedan unidades
    def hay_stock(self):
        return self.stock > 0

    # Resta una unidad cuando se vende
    def vender(self):
        self.stock = self.stock - 1

    def __str__(self):
        return f"[{self.codigo}] {self.nombre}: ${self.precio:.2f} (quedan {self.stock})"
