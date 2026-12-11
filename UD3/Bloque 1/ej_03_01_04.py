# Ejercicio 4 bloque 1 UD3

try:
    with open("accesos.log", "r", encoding="utf-8") as f:
        contador = 1
        for linea in f:
            print(f"{contador}: {linea.strip()}")
            contador += 1

except FileNotFoundError:
    print("El fichero accesos.log no existe")
