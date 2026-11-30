# 7. Escribir un programa que cree un diccionario vacío y lo vaya llenado con información sobre una persona (por ejemplo nombre, edad, sexo, teléfono, correo electrónico, etc.) que se le pida al usuario. Cada vez que se añada un nuevo dato debe imprimirse el contenido del diccionario.

persona = {}

while True:
    dato = input("¿Qué dato desea guardar? (Escriba x para terminar): ")

    if dato.lower() == "x":
        break

    valor = input("Ingrese el valor de " + dato + ": ")
    persona[dato] = valor

    print("Contenido actual del diccionario:")
    print(persona)

print("Diccionario final:")
print(persona)
