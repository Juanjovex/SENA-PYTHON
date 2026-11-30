# herencia: es la posibilidad de compartir atributos y metodos
# entre clases y que diferentes clases hereden de otras

class Persona:

    """
    nombre
    apellidos
    altura
    edad
    """
    def getNombre(self):
        return self.nombre

    def getApellidos(self):
        return self.apellidos

    def getAltura(self):
        return self.altura

    def getEdad(self):
        return self.edad 

    def setNombre(self, nombre):
        self.nombre = nombre

    def setApellidos(self, apellidos):
        self.apellidos = apellidos  

    def setAltura(self, altura):
        self.altura = altura   

    def setEdad(self, edad):
        self.edad = edad
        
    def hablar(self):
        return "estoy hablando"    

    def caminar(self):
        return "estoy caminando"  

    def dormir(self):
        return "estoy durmiendo"   

class Imformatico(Persona):
    """
    lenguajes
    experiencia
    """ 
    def __init__(self):
        self.lenguajes = " HTML, CSS, JAVASCRIPT, PHP"
        self.experiencia = 5

    def getLenguajes(self):
        return self.lenguajes

    def aprender(self, lenguajes):
        self.lenguajes = lenguajes
        return self.lenguajes

    def programar(self):
        return "estoy programando"

    def repararPC(self):
        return " He reparado tu PC"

class Tecnicoredes(Imformatico):

    def __init__(self):
        super().__init__()
        self.auditarRedes = "experto"
        self.experienciaRedes = 15

    def auditar(self):
        return "estoy auditando una red"  
    
    