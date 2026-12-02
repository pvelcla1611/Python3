asignaturas =["Matematicas, Física, Química, Historia y Lengua"]
notas = []

for asignatura in asignaturas:
    nota = input("Introduce la nota de " + asignaturas + ": ")
    notas.append(nota)

for i in range(len(asignaturas)):
    print("En", asignaturas[i], "has sacado", notas[i])