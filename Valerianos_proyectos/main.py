from productos import Producto
from pedidos import mostrar_catalogo, agregar_al_carrito, calcular_total, generar_ticket_txt, ver_historial_tickets, ver_y_modificar_carrito

def ejecutar_sistema():
    # 1. Cargar productos iniciales (Inventario de prueba)
    inventario = [
        Producto("P01", "Torta de Chocolate", 45.0, 10),
        Producto("P02", "Cheesecake de Fresa", 50.0, 5),
        Producto("P03", "Keke de Zanahoria", 30.0, 8),
        Producto("P04", "Alfajores Artesanales (x6)", 15.0, 20)
    ]
    
    carrito_compras = []
    
    print("¡Bienvenido al Sistema de Pedidos de Valerianos Pastelería Fina! 🍰")
    
    # 2. Bucle principal del menú
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Ver catálogo de productos")
        print("2. Agregar producto al carrito")
        print("3. Ver y modificar carrito de compras")
        print("4. Ver total y finalizar compra")
        print("5. Ver historial de tickets")
        print("6. Salir")

        opcion_str = input("Seleccione una opción (1-6): ")

        if not opcion_str.isdigit():
            print("❌ Error: Por favor, ingrese un número válido del 1 al 6.")
            continue

        opcion = int(opcion_str)

        if opcion == 1:
            mostrar_catalogo(inventario)
        elif opcion == 2:
            mostrar_catalogo(inventario)
            agregar_al_carrito(carrito_compras, inventario)
        elif opcion == 3:
            ver_y_modificar_carrito(carrito_compras, inventario)
        elif opcion == 4:
            if len(carrito_compras) > 0:
                print("\n--- FINALIZAR COMPRA ---")
                nombre_cliente = input("Ingrese su nombre completo: ")

                total_pagar = 0
                print("\n--- RESUMEN DE SU PEDIDO ---")
                for item in carrito_compras:
                    subtotal = item["precio"] * item["cantidad"]
                    total_pagar += subtotal
                    print(f"- {item['producto']} (Cant: {item['cantidad']}) -> S/. {subtotal:.2f}")
                print(f"TOTAL A PAGAR: S/. {total_pagar:.2f}")
                print("-" * 40)

                generar_ticket_txt(nombre_cliente, carrito_compras, total_pagar)
                print("¡Gracias por su compra en Valerianos! Su pedido está en camino a casa 🛵")
                break
            else:
                print("Su carrito está vacío. Agregue productos primero.")
        elif opcion == 5:
            ver_historial_tickets()
        elif opcion == 6:
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Elija un número entre 1 y 6.")

if __name__ == "__main__":
    ejecutar_sistema()