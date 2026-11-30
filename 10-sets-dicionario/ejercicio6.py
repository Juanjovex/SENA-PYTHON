# 6. Escribir un programa que almacene el diccionario con los créditos de las asignaturas de un curso {'Matemáticas': 6, 'Física': 4, 'Química': 5} y después muestre por pantalla los créditos de cada asignatura en el formato <asignatura> tiene <créditos> créditos. Al final debe mostrar también el número total de créditos del curso.

creditos = {
    "Matemáticas": 6,
    "Física": 4,
    "Química": 5
}

total = 0

for asignatura, cantidad in creditos.items():
    print(asignatura, "tiene", cantidad, "créditos")
    total = total + cantidad

print("El número total de créditos del curso es:", total)
