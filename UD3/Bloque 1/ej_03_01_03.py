# Ejercicio 3 bloque 1 UD3

with open("accesos.log", "w", encoding="utf-8") as f:
    f.write("Entreda: Ana 8:00\n")
    f.write("Entrada: Luis 8:05\n")

with open("accesos.log", "a", encoding="utf-8") as f:
    f.write("Salida: Ana 14:00\n")
    f.write("Salida: Luis 14:10")

with open("accesos.log", "r", encoding="utf-8") as f:
    for linea in f:
        print(linea.strip())

# si se usa primero "a" crea el fichero igualmente