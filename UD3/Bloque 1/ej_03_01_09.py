# Ejercicio 9 bloque 1 UD3

from pathlib import Path

datos = Path("datos")
datos.mkdir(exist_ok=True)

informes = Path("informes")
informes.mkdir(exist_ok=True)

print("CARPETA GLOBAL:")
for fichero in datos.parent.iterdir():
    carpeta = "Carpeta" if fichero.is_dir() else "Archivo"
    print(fichero.name, "->", carpeta)

    if fichero.name == "alumnos.txt" or fichero.name == "avisos.txt":
        fichero.copy_into(datos)

print("\nCARPETA DATOS")
with open(informes / "inventario.txt", "w", encoding="utf-8") as f:
    for fichero in datos.glob("*.txt"):
        lineas = fichero.read_text(encoding="utf-8").splitlines()
        print(fichero.name, "->", len(lineas), "lineas")
        f.write(f"{fichero.name} -> {len(lineas)} lineas\n")

if (informes / "inventario.txt").exists():
    print("\nEl informe existe")
    print("RUTA COMPLETA:")
    print((informes / "inventario.txt").absolute())
else:
    print("\nEl informe no se ha generado")