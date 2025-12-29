from functools import reduce

# entrada datos
entrada_nombres = input("Ingrese los nombres separados por coma: ")
entrada_notas = input("Ingrese las notas separadas por coma: ")

# entrada a lista sin mod
nombres = tuple(filter(None, map(lambda x: x.strip(), entrada_nombres.split(","))))
notas = tuple(map(lambda x: int(x.strip()), filter(None, entrada_notas.split(","))))

# funciones puras

def asociar_nombres_notas(lista_nombres, lista_notas):
    return tuple(zip(lista_nombres, lista_notas))

def filtrar_aprobados(estudiantes, corte=70):
    return tuple(filter(lambda e: e[1] >= corte, estudiantes))

def obtener_nombres(estudiantes):
    return tuple(map(lambda e: e[0], estudiantes))

def promedio_notas(lista_notas):
    total = reduce(lambda acc, n: acc + n, lista_notas, 0)
    return (total / len(lista_notas)) if lista_notas else 0

def filtrar_reprobados(estudiantes):
    return list(filter(lambda e: e[1] < 70, estudiantes))


# procesamiento 
estudiantes= asociar_nombres_notas(nombres, notas)
aprobados= filtrar_aprobados(estudiantes)
nombres_aprobados= obtener_nombres(aprobados)
promedio_general= promedio_notas(notas)
reprobados = filtrar_reprobados(estudiantes)
nombres_reprobados = obtener_nombres(reprobados)


# salida
print("Estudiantes y notas:")
print(estudiantes)

print("\nEstudiantes aprobados:")
print(aprobados)

print("\nNombres de aprobados:")
print(nombres_aprobados)

print("\nPromedio general deel grupo:")
print(promedio_general)

print("\nEstudiantes reprobados:")
print(reprobados)

print("\nNombres de reprobados:")
print(nombres_reprobados)
