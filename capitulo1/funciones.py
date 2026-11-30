'''
Funciones:
    1- No retornan
    2- Si retornan
'''

#método que convierte una lista de nombres a mayúscula
def convert(nombres:list[str])->None:
    for t in nombres:
        print(t.upper())
    
convert(["daniel","alan","berenice"])


#método que si retorna

def factorial(numero:int)->int:
    resultado=1
    for t in range(numero,0,-1):
        resultado=resultado*t
    return resultado


print(factorial(5))