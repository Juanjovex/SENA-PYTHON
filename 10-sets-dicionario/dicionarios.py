"""
tipo de dato que almacena un conjunto de datos
en formato clave valor
es parecido a un array asociativo o un objeto json

"""

persona = {
    "nombre": "carlos",
    "apellidos": "paz",
    "correo": "carlospaz@gmail.com"
}
#print(persona["correo"])

#lista con dicionarios 
contactos = [
    {
        'nombre': 'Juan',
        'email': 'juan@gmail.com'
    },
    {
        'nombre': 'Carlos',
        'email': 'carlos@gmail.com' 
    },
    {
        'nombre': 'Pedro',
        'email': 'pedro@gmail.com' 
    }
]
contactos[0]['nombre'] = "Juancito"
print(contactos[0]['nombre'])

print("\nListado de contactos: ")
print("----------------------------------")

for contacto in contactos:
    print(f"Nombre del contacto: {contacto['nombre']}")
    print(f"Email del contacto: {contacto['email']}")
    print("----------------------------------")