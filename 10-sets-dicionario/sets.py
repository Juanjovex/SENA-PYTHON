
"""
SET es un tipo de dato para tener una conexion de valores
pero no tiene no indice ni orden
"""

personas = {
    "carlos",
    "sandra",
    "Pedro",
    "Juan"
}
personas.add("Valeria")
personas.remove("sandra")

print(type(personas))
print(personas)