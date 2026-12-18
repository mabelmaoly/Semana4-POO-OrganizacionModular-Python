# Café Maoly

Tarea de la Semana 4 de Programación Orientada a Objetos.

Realizado por: **Maoly Patricia Sánchez Espinoza**

## ¿Qué hace el programa?
Simula una pequeña cafetería: se registran productos y clientes, se toman pedidos, se descuenta el stock y al final se muestra la cuenta de cada cliente.

## Requisitos
- Tener instalado python

para verificar si lo tenemos instalados corremos este comando
```
python --version
```

## Ejecución
Entrar a la carpeta `restaurante_app` y escribir:
```
python main.py
```

## Esqueleto del proyecto
```
restaurante_app/
├── modelos/
│   ├── cliente.py       
│   └── producto.py     
├── servicios/
│   └── restaurante.py   
└── main.py              
```

## Reflexión de la tarea
Trabajar con módulos permite que cada clase se ocupe de lo suyo: Producto controla su stock, Cliente guarda sus pedidos y calcula su cuenta, Restaurante administra las ventas y el inventario, y main.py solo arma la simulación. Esta división de responsabilidades facilita corregir o ampliar una parte del programa sin romper las demás y vuelve el proyecto más claro de leer y mantener.
