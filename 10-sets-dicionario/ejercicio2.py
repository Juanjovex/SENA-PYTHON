# 2. Escribir un programa que pregunte al usuario su nombre, edad, dirección y teléfono y lo guarde en un diccionario. Después debe mostrar por pantalla el mensaje <nombre> tiene <edad> años, vive en <dirección> y su número de teléfono es <teléfono>.

persona = {}

persona["nombre"] = input("Ingrese su nombre: ")
persona["edad"] = input("Ingrese su edad: ")
persona["direccion"] = input("Ingrese su dirección: ")
persona["telefono"] = input("Ingrese su teléfono: ")

print(persona["nombre"], "tiene", persona["edad"], "años, vive en",
      persona["direccion"], "y su número de teléfono es",
      persona["telefono"])
