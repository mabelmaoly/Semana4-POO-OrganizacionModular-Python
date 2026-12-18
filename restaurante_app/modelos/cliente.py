class Cliente:

    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo
        self.pedidos = []  # productos que ha comprado

    # Guarda un producto en la lista del cliente
    def agregar_pedido(self, producto):
        self.pedidos.append(producto)

    # Suma el precio de todo lo que pidió
    def total_a_pagar(self):
        total = 0
        for producto in self.pedidos:
            total = total + producto.precio
        return total

    def __str__(self):
        return f"{self.nombre} <{self.correo}>"
