# Ejercicio 8 bloque 1 UD3

mediaA = 0
mediaB = 0
alumnosA = 0
alumnosB = 0
masNota = ["", 0]
aprobados = []

with open("alumnos.txt", "r", encoding="utf-8") as f:
    for linea in f:
        nombre, grupo, nota = linea.strip().split(",")
        aprobado = "Aprobado" if float(nota) >= 5  else "Suspenso"
        print(nombre + ", Grupo " + grupo + ",", nota, "->", aprobado)

        mediaA += float(nota) if grupo == "A" else 0
        mediaB += float(nota) if grupo == "B" else 0
        alumnosA += 1 if grupo == "A" else 0
        alumnosB += 1 if grupo == "B" else 0
        
        if float(nota) > masNota[1]:
            masNota[0] = nombre
            masNota[1] = float(nota)

        if aprobado == "Aprobado":
            aprobados.append((nombre, grupo, nota))

with open("aprobados.txt", "w", encoding="utf-8") as f:
    for nombre, grupo, nota in aprobados:
        f.write(f"{nombre},{grupo},{nota}\n")

print("Nota media grupo A:", round(mediaA / alumnosA, 2))
print("Nota media grupo B:", round(mediaB/ alumnosB, 2))
print("Alumno con la nota más alta:", masNota[0] + ",", round(masNota[1], 2))