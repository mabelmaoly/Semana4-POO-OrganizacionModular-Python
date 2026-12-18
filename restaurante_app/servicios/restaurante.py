class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def registrar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    # Vende un producto a un cliente si hay unidades
    def tomar_pedido(self, cliente, producto):
        if producto.hay_stock():
            producto.vender()
            cliente.agregar_pedido(producto)
            print(f"Pedido listo: {producto.nombre} para {cliente.nombre}")
        else:
            print(f"Lo sentimos, no queda {producto.nombre}")

    def ver_inventario(self):
        print("\n** Inventario **")
        for producto in self.productos:
            print(f"  {producto}")

    # Muestra lo que consumió cada cliente y su total
    def ver_cuentas(self):
        print("\n** Cuentas de clientes **")
        for cliente in self.clientes:
            print(f"  {cliente}")
            for producto in cliente.pedidos:
                print(f"     - {producto.nombre}")
            print(f"     Total: ${cliente.total_a_pagar():.2f}")
