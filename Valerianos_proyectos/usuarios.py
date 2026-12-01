import os

ARCHIVO_USUARIOS = "usuarios.txt"

def cargar_usuarios():
    usuarios = [{"usuario": "admin", "clave": "1234"}]
    if os.path.exists(ARCHIVO_USUARIOS):
        with open(ARCHIVO_USUARIOS, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split(",")
                if len(datos) == 2:
                    usuarios.append({"usuario": datos[0], "clave": datos[1]})
    return usuarios

def guardar_usuario(nuevo_usuario, nueva_clave):
    with open(ARCHIVO_USUARIOS, "a", encoding="utf-8") as archivo:
        archivo.write(f"{nuevo_usuario},{nueva_clave}\n")