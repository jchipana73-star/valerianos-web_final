import os

def mostrar_catalogo(productos):
    print("\n--- CATÁLOGO DE PASTELERÍA VALERIANOS ---")
    for prod in productos:
        print(prod.mostrar_info())
    print("-" * 40)

def agregar_al_carrito(carrito, productos):
    codigo = input("Ingrese el código del producto que desea comprar: ").upper()
    
    producto_encontrado = None
    for p in productos:
        if p.codigo == codigo:
            producto_encontrado = p
            break
            
    if producto_encontrado:
        if producto_encontrado.stock > 0:
            while True:
                cantidad_str = input(f"¿Cuántas unidades de {producto_encontrado.nombre} desea?: ")
                try:
                    cantidad = int(cantidad_str)
                    break
                except ValueError:
                    print("❌ Error: Ingrese un número entero válido.")

            if cantidad <= producto_encontrado.stock and cantidad > 0:
                carrito.append({
                    "producto": producto_encontrado.nombre,
                    "precio": producto_encontrado.precio,
                    "cantidad": cantidad
                })
                producto_encontrado.stock -= cantidad
                print(f"¡Éxito! Se añadió {cantidad}x {producto_encontrado.nombre} al carrito.")
            else:
                print("Error: Cantidad no válida o supera el stock disponible.")
        else:
            print("Lo sentimos, este producto está agotado.")
    else:
        print("Error: El código de producto no existe.")

def ver_y_modificar_carrito(carrito, productos):
    if not carrito:
        print("\n📭 Su carrito de compras está vacío actualmente.")
        return
    
    print("\n--- SU CARRITO DE COMPRAS ACTUAL ---")
    for indice, item in enumerate(carrito, 1):
        subtotal = item["precio"] * item["cantidad"]
        print(f"[{indice}] {item['producto']} - Cant: {item['cantidad']} - Subtotal: S/. {subtotal:.2f}")
    print("-" * 40)
    
    accion = input("¿Desea eliminar algún producto del carrito? (s/n): ").strip().lower()
    if accion == 's':
        try:
            num_item = int(input("Ingrese el número del producto que desea quitar: "))
            if 1 <= num_item <= len(carrito):
                item_eliminado = carrito.pop(num_item - 1)
                
                # Devolvemos el stock al producto original en el inventario
                for p in productos:
                    if p.nombre == item_eliminado["producto"]:
                        p.stock += item_eliminado["cantidad"]
                        break
                        
                print(f"🗑️ Se ha eliminado '{item_eliminado['producto']}' del carrito y se restauró su stock.")
            else:
                print("❌ Número de producto fuera de rango.")
        except ValueError:
            print("❌ Error: Por favor, ingrese un número válido.")

def calcular_total(carrito):
    total = 0
    print("\n--- RESUMEN DE SU PEDIDO ---")
    for item in carrito:
        subtotal = item["precio"] * item["cantidad"]
        total += subtotal
        print(f"- {item['producto']} (Cant: {item['cantidad']}) -> S/. {subtotal:.2f}")
    print(f"TOTAL A PAGAR: S/. {total:.2f}")
    print("-" * 40)

def generar_ticket_txt(cliente, carrito, total):
    nombre_archivo = f"ticket_{cliente.lower().replace(' ', '_')}.txt"
    
    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        archivo.write("========================================\n")
        archivo.write("        VALERIANOS - PASTELERÍA FINA      \n")
        archivo.write("========================================\n")
        archivo.write(f"Cliente: {cliente}\n")
        archivo.write("----------------------------------------\n")
        archivo.write("PRODUCTOS COMPRADOS:\n")
        
        for item in carrito:
            subtotal = item["precio"] * item["cantidad"]
            archivo.write(f"- {item['producto']} x {item['cantidad']} -> S/. {subtotal:.2f}\n")
            
        archivo.write("----------------------------------------\n")
        archivo.write(f"TOTAL PAGADO: S/. {total:.2f}\n")
        archivo.write("========================================\n")
        archivo.write("¡Gracias por su preferencia! 🍰\n")
        
    print(f"\n[Sistema] ¡Ticket generado con éxito! Se guardó el archivo: {nombre_archivo}")

def ver_historial_tickets():
    print("\n--- HISTORIAL DE TICKETS DE VENTA ---")
    
    archivos_en_carpeta = os.listdir()
    lista_tickets = [archivo for archivo in archivos_en_carpeta if archivo.startswith("ticket_") and archivo.endswith(".txt")]
    
    if not lista_tickets:
        print("📭 No hay tickets registrados todavía.")
        return

    print(f"Se encontraron {len(lista_tickets)} ticket(s) guardado(s):")
    for indice, archivo in enumerate(lista_tickets, 1):
        print(f"[{indice}] {archivo}")
        
    print("-" * 40)
    Elegir = input("Ingrese el nombre exacto del ticket que desea leer (o presione Enter para volver): ").strip()
    
    if Elegir in lista_tickets:
        print(f"\n--- LEYENDO ARCHIVO: {Elegir} ---")
        with open(Elegir, "r", encoding="utf-8") as archivo_txt:
            contenido = archivo_txt.read()
            print(contenido)
        print("=" * 40)
    elif Elegir != "":
        print("❌ Archivo no encontrado.")