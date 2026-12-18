from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    cafeteria = Restaurante("Café Maoly")

    # Objetos de tipo Producto
    cafe = Producto("P01", "Café pasado", 1.25, 10)
    empanada = Producto("P02", "Empanada de queso", 0.75, 5)
    torta = Producto("P03", "Torta de chocolate", 2.50, 1)

    # Objetos de tipo Cliente
    luis = Cliente("Luis Vera", "luis.vera@example.com")
    maria = Cliente("María Cedeño", "maria.cedeno@example.com")

    # Se registran en el sistema
    for producto in [cafe, empanada, torta]:
        cafeteria.registrar_producto(producto)

    for cliente in [luis, maria]:
        cafeteria.registrar_cliente(cliente)

    print(f"Bienvenidos a {cafeteria.nombre}\n")

    # Pedidos de prueba
    cafeteria.tomar_pedido(luis, cafe)
    cafeteria.tomar_pedido(luis, torta)
    cafeteria.tomar_pedido(maria, empanada)
    cafeteria.tomar_pedido(maria, torta)  # ya no queda torta

    cafeteria.ver_inventario()
    cafeteria.ver_cuentas()


# Punto de arranque del programa
if __name__ == "__main__":
    main()
