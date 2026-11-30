import datetime
import hashlib
import usuarios.conexion as conexion

connect =conexion.conetar()
database = connect[0]
cursor = connect[1]

class Usuario:
    def __init__(self, nombre, apellidos, email, password):
        self.nombre = nombre
        self.apellidos = apellidos
        self.email = email
        self.password = password

    def registrar(self):
        fecha = datetime.datetime.now()

        #cifrar contraseña
        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        sql = "INSERT INTO usuarios VALUES (null, %s, %s, %s, %s, %s)"
        Usuario = (self.nombre, self.apellidos, self.email, cifrado.hexdigest(), fecha)

        try:
             cursor.execute(sql, Usuario)
             database.commit()
             result =[cursor.rowcount, self]
        except:
            result =[0, self]     

        return result

    def identificar(self):
        #consulta sql
        sql = "SELECT * FROM usuarios WHERE email = %s AND password = %s"

        cifrado = hashlib.sha256()
        cifrado.update(self.password.encode('utf8'))

        # datos para consulta
        Usuario = (self.email, cifrado.hexdigest())

        cursor.execute(sql, Usuario)
        result = cursor.fetchone()
        return result


