
# Importar modulo
import sqlite3

# Conexión a base de datos
conexion = sqlite3.connect('prueba.db')

# Crear Cursor
cursor = conexion.cursor()

# Crear tabla
cursor.execute("""CREATE TABLE IF NOT EXISTS productos(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               titulo varchar(255),
               descripcion text,
               precio INTEGER
               )""")

# Guardar los cambios
conexion.commit()
"""
# Insertar datos
cursor.execute("INSERT INTO productos VALUES(null, 'el primer producto', 'descripcion de mi producto', 500)")
conexion.commit()
"""
# Borrar registros
# cursor.execute("DELETE FROM productos")

# Insertar muchos a la vez
productos = [
    ("portatil", "15 pulgadas", 700000),
    ("Telefono movil", "Iphone", 5400000),
    ("Procesador", "Core 7", 450000),
    ("Tablet", "10 pulgadas", 54000),
]

cursor.executemany("INSERT INTO productos VALUES (null,?,?,?)", productos)
conexion.commit()

# actualizar

cursor.execute("UPDATE productos SET precio = 600 WHERE precio = 500")

# Listar datos que se encuentren en la base de datos
cursor.execute("SELECT * FROM productos WHERE precio <=10000")
productos = cursor.fetchall()

for producto in productos:
    print("ID: ", producto[0])
    print("Titulo: ", producto[1])
    print("Descripcion: ", producto[2])
    print("Precio: ", producto[3])
    print("\n")

# Cerrar la conexión
conexion.close()
