'''
Abstracción:
    Representación de un objeto del mundo real en código
'''
class Arma:
    #constructor de clase
    def __init__(self, nombre:str, calibre:str):
        self.nombre=nombre
        self.calibre=calibre
        print("objeto creado en ", self)

#crear armas
arma1=Arma("Glok", "9mm")
arma2=Arma("FX","5.56mm")
arma3=arma1

print(arma1.nombre)
print(arma2.nombre)
print(arma3.nombre)

'''
Encapsulación: Es la protección de atributos de una clase
'''
print(".-.-.-.-.-.-.-.-.-.-.-.-.")

class Cuenta:
    def  __init__(self, numero:int, cliente:str, saldo:float):
        self.numero=numero
        self.cliente=cliente
        self.__saldo=saldo #private
        
    @property #metodo de lectura
    def saldo(self):
        return self.__saldo
    
    @saldo.setter #método de escritura de saldo
    def saldo(self, nuevo):
        self.__saldo=nuevo
        

cuenta1=Cuenta(1234,"jorge",2000)
cuenta1.saldo=1000
print(cuenta1.saldo, cuenta1.cliente)


'''
Herencia: Es la capacidad de clases heredar de otras clase y 
crear categorias de objetos
'''
class Vehiculo: #clase padre (superclass)
    def __init__(self, nombre:str, marca:str, velocidad:str):
        self.nombre=nombre
        self.marca=marca
        self.velocidad=velocidad

class Auto(Vehiculo): #clase hija (subclass)
    def __init__(self, nombre, marca, velocidad):
        super().__init__(nombre, marca, velocidad)
        
class Barco(Vehiculo): #clase hija (subclass)
    def __init__(self, nombre, marca, velocidad):
        super().__init__(nombre, marca, velocidad)
        
        
print("-.-.-.-.-.-.-.-.-.")

auto1=Auto("Bocho","VW", "100 Km/h")
barco=Barco("Titanic","NA","40 Km/h")

print("el auto es un vehiculo? ", isinstance(auto1, Vehiculo))
print("el barco es un vehiculo? ", isinstance(barco, Vehiculo))
print("el auto es un auto? ", isinstance(auto1, Auto))
print("el barco es un barco? ", isinstance(barco, Barco))
print("el barco es un auto? ", isinstance(barco, Auto))