import os

# Ruta de la carpeta con los archivos .log
ruta = "C:/Users/jesus/Documents/logs"
archivos = [f for f in os.listdir(ruta) if f.endswith(".log")]

contador = 1
for archivo in archivos:
    nuevo_nombre = f"nombre_apellido_{contador}.log"
    os.rename(os.path.join(ruta, archivo), os.path.join(ruta, nuevo_nombre))
    print(f"{archivo} -> {nuevo_nombre}")
    contador += 1
