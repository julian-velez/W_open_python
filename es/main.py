# Abre (o crea si no existe) un archivo llamado "ejemplo.txt" en modo escritura ("w")
# La variable 'archivo' representa el archivo dentro del bloque 'with'
with open("ejemplo.txt", "w") as archivo:

    # Escribe el texto dentro del archivo
    archivo.write("hola julian Velez G")

    # Imprime en pantalla el nombre del archivo
    print("ejemplo.txt")

    # Imprime un mensaje indicando que todo salió bien
    print("Archivo creado y texto escrito exitosamente.")

