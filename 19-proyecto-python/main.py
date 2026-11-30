"""
proyecto python y mysql de consola
- abrir un asistenete
- login
- si elegimos registro creara un usuario en la base de datos
- si elegimos login, identifica al usuario y nos pregunta
-crear nota, mostrar notas , borrarlas
"""
from usuarios import acciones
print("""
Acciones disponibles
-registro
-login    
""")

hazel = acciones.acciones()
accion = input("que quieres hacer? ")

if accion == "registro":
    hazel.registro()
elif accion == "login":
    hazel.login()



    #jota
