# Ejercicio 10 bloque 1 UD3

from pathlib import Path

# Parte 1
datos = Path("datos")
datos.mkdir(exist_ok=True)

while True:
    nombre = input("Introduce un nombre: ")
    if nombre == "fin": break
    grupo = input("Introduce un grupo: ")
    nota = float(input("Introduce una nota: "))

    while nota < 0 or nota > 10: 
        print("Nota inválida")
        nota = float(input("Introduce una nota: "))

    with open(datos / "notas.txt", "a", encoding="utf-8") as f:
        f.write(f"{nombre},{grupo},{nota}\n")

# Parte 2
alumnos = 0
media = 0
aprobados = 0
suspensos = 0

print()
with open(datos / "notas.txt", "r", encoding="utf-8") as f:
    for linea in f:
        datos = linea.strip().split(",")
        print(f"- {datos[0]} ({datos[1]}): {datos[2]}")

        alumnos += 1
        media += float(datos[2])
        aprobados += 1 if float(datos[2]) >= 5 else 0
        suspensos += 1 if float(datos[2]) < 5 else 0

print("\nNúmero total de alumnos:", alumnos)
print("Nota media:", media / alumnos)
print("Número de aprobados:", aprobados)
print("Número de suspensos:", suspensos)