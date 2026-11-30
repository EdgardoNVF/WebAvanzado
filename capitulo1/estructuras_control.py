'''
if - else
    Crear una aplicación que me ayude a validar si una 
    edad es par o impar
'''
edad=int(input("Escribe edad: "))

if edad%2==0:
    print(edad, " es par")
else:
    print(edad, " es impar")


#if pequeño
#validar si una persona es mayor de edad
edad_persona=int(input("Edad persona: "))
mensaje= "mayor de edad" if edad_persona>17 else "menor de edad"
print(edad_persona, " ", mensaje)