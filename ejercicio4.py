diccionario_tareas = {}

cantidad_tareas = int(input("Ingrese la cantidad de tareas de la asignatura: ")) # el unico cambio que hice respeto a mi ejercicio anterior

for i in range(1, cantidad_tareas + 1):
    tarea = input("Ingrese el nombre de la tarea " + str(i) + ": ")
    ponderacion = float(input("Ingrese la ponderación de la tarea " + tarea + " (%): "))
    nota = float(input("Ingrese la nota obtenida en la tarea " + tarea + " (0.0 - 5.0): "))
    diccionario_tareas[tarea] = ponderacion, nota
    print("-------------------------")

nota_final = 0
ponderacion_total = 0

for clave in diccionario_tareas:
    ponderacion, nota = diccionario_tareas[clave]
    print("Tarea:", clave)
    print("Ponderación:", ponderacion, "%")
    print("Nota obtenida:", nota, "\n")
    nota_final += (ponderacion * nota) / 100
    ponderacion_total += ponderacion

if nota_final >= 4.5 and nota_final <= 5.0:
    desempeño = "Excelente"
elif nota_final >= 3.0 and nota_final < 4.5:
    desempeño = "Bueno"
elif nota_final >= 2.5 and nota_final < 3.0:
    desempeño = "Regular"
else:
    desempeño = "Deficiente"

print("Nota final del curso:", nota_final)
print("Ponderación total evaluada:", ponderacion_total, "%")
print("Desempeño final:", desempeño)