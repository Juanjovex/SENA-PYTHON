# progamacion orientada a objetos (POO - OOP)
# definir una clase (molde para crear mas objetos de ese mismo tipo)
#(vehiculo) con caracteristicas similares

class Vehiculo:
    # atributos o propiedades de un objeto (vehiculo)
    color = "rojo"
    marca = "ferrari"
    modelo = "aventador"
    velocidad = 300
    caballos = 500
    plazas = 2

    #metodos, son acciones que hase el objeto (vehiculo)->(funciones)
    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo
         
    def acelerar (self):
        self.velocidad += 1

    def frenar (self):
        self.velocidad -= 1

    def getVelocidad(self):
        return self.velocidad

# fin definiciones de clase

# crear objetos / instalar la clase

vehiculo = Vehiculo()

print("VEHICULO 1: ")
vehiculo.setColor ("amarillo")
vehiculo.setModelo("murcielago")


print(vehiculo.marca, vehiculo.getModelo(), vehiculo.getColor() )
print("velocidad actual: ", vehiculo.getVelocidad())

vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.acelerar()
vehiculo.frenar()
print("velocidad nueva: ", vehiculo.getVelocidad())
print("------------------------")
# crear mas objetos
vehiculo2 = Vehiculo()

vehiculo2.setColor("verde")
vehiculo2.setModelo("gallardo")
print("VEHICULO 2: ")

print(vehiculo2.getColor())

print(vehiculo2.marca, vehiculo2.getModelo(), vehiculo2.getColor() )
