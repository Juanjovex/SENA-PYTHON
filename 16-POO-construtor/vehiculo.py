class Vehiculo:
    # atributos o propiedades de un objeto (vehiculo)
    color = "rojo"
    marca = "ferrari"
    modelo = "aventador"
    velocidad = 300
    caballos = 500
    plazas = 2

    soy_publico = " hola, soy un atributo publico"
    __soy_privado= "hola, soy un atributo privado"

    def __init__(self, color, marca, modelo, velocidad, caballos, plazas):
        self.color = color
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
        self.caballos = caballos
        self.plazas = plazas
        

    #metodos, son acciones que hase el objeto (vehiculo)->(funciones)
    
    def getPrivado(self):
        return self.__soy_privado

    def setColor(self, color):
        self.color = color

    def getColor(self):
        return self.color

    def setModelo(self, modelo):
        self.modelo = modelo

    def getModelo(self):
        return self.modelo

    def setMarca(self, marca):
        self.marca = marca

    def getMarca(self):
        return self.marca
         
    def acelerar (self):
        self.velocidad += 1

    def frenar (self):
        self.velocidad -= 1

    def getVelocidad(self):
        return self.velocidad

    def getInfo(self):
        info = "------imformacion del vehiculo--------"
        info += "\n Color: "+ self.getColor()
        info += "\n Marca: "+ self.getMarca()
        info += "\n Modelo: "+ self.getModelo()
        info += "\n Velocidad: "+ str(self.getVelocidad())

        return info