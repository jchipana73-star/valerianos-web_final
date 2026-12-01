import os
from datetime import datetime

ARCHIVO_CONTADOR = "contador.txt"

def obtener_siguiente_numero_boleta():
    numero = 1
    if os.path.exists(ARCHIVO_CONTADOR):
        with open(ARCHIVO_CONTADOR, "r", encoding="utf-8") as f:
            contenido = f.read().strip()
            if contenido.isdigit():
                numero = int(contenido) + 1
                
    with open(ARCHIVO_CONTADOR, "w", encoding="utf-8") as f:
        f.write(str(numero))
        
    return numero

def generar_ticket_txt(nombre_cliente, carrito, total):
    num_boleta = obtener_siguiente_numero_boleta()
    codigo_boleta = f"B001-{num_boleta:05d}"
    
    ahora = datetime.now()
    fecha_emision = ahora.strftime("%d/%m/%Y")
    hora_emision = ahora.strftime("%H:%M:%S")
    
   
    nombre_limpio = "".join(c for c in nombre_cliente if c.isalnum() or c in (" ", "_")).strip().replace(" ", "_")
    nombre_archivo = f"boleta_{codigo_boleta}_{nombre_limpio}.txt"
    
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        f.write("=============================================\n")
        f.write("          VALERIANOS PASTELERÍA FINA         \n")
        f.write("             BOLETA DE VENTA                 \n")
        f.write("=============================================\n")
        f.write(f" N° BOLETA : {codigo_boleta}\n")
        f.write(f" FECHA     : {fecha_emision}\n")
        f.write(f" HORA      : {hora_emision}\n")
        f.write(f" CLIENTE   : {nombre_cliente}\n")
        f.write("---------------------------------------------\n")
        f.write(" DETALLE DE LA COMPRA:\n")
        for item in carrito:
            subtotal = item['precio'] * item['cantidad']
            f.write(f" - {item['producto']} (x{item['cantidad']}) -> S/. {subtotal:.2f}\n")
        f.write("---------------------------------------------\n")
        f.write(f" TOTAL A PAGAR : S/. {total:.2f}\n")
        f.write("=============================================\n")
        f.write("         ¡GRACIAS POR SU PREFERENCIA!        \n")
        f.write("=============================================\n")
        
    
    return nombre_archivo