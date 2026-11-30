import mysql.connector

# conexion a base de datos
database = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="master_python"
)

# la conexion ah sido correcta
#print(database)
#cursor que nos permite ejecutar las consultas
cursor = database.cursor(buffered=True)
# crear base de datos
"""
cursor.execute("CREATE DATABASE IF NOT EXISTS master_python")
#mostrar las base de datos creadas
cursor.execute("SHOW DATABASES")

for bd in cursor:
    print(bd)
"""

# Crear tablas
cursor.execute("""
CREATE TABLE IF NOT EXISTS vehiculos(
    id int(10) auto_increment not null,
    marca varchar(40) not null,
    modelo varchar(40) not null,
    precio float(10,2) not null,
    CONSTRAINT pk_vehiculo PRIMARY KEY(id)
)
""") 
"""
# mostrar las tablas creadas en la base de datos
cursor.execute("SHOW TABLES")
for table in cursor:
    print(table)
"""
#insertar registros en la tabla

#cursor.execute("INSERT INTO vehiculos VALUES (null, 'opel', 'Astra', 18500)")   
carros = [
    ('seat', 'ibiza', '5000'),
    ('renault', 'clio', '15000'),
    ('citroen', 'saxo', '2000'),
    ('mercedes', 'clase C', '35000'),
]
#cursor.executemany("INSERT INTO vehiculos VALUES(null, %s, %s, %s)", carros)
database.commit() 

#listar imformacion de la tabla o base de datos

cursor.execute("SELECT * FROM vehiculos WHERE precio <=5000 AND marca = 'seat'")

result = cursor.fetchall()
print("---------TODOS MIS CARROS------------")
for carro in result:
    print(carro[1], carro[3])

cursor.execute("SELECT *FROM vehiculos")
carro = cursor.fetchone()
print(carro)

# ilimar datos
cursor.execute("DELETE FROM vehiculos WHERE marca = 'mercedes' ")
database.commit()

print(cursor.rowcount, "Borrados")

#actualizar 
cursor.execute("UPDATE vehiculos SET modelo='leon' WHERE marca='seat'")
database.commit()
print(cursor.rowcount, "actualizados")