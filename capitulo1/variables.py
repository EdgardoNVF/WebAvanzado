'''
Asignación dinámica: Es la capacidad de una variable
de poder tomar cualquier tipo de dato
Snake Case: 
    nombre_variable=valor
'''
nombre_usuario:str="Daniel" #str
edad_usuario=34 #int
sueldo_usuario=2520.50 #float
usuario_activo=True #bool

print("nombre_usuario: ",type(nombre_usuario))
print("edad_usuario: ", type(edad_usuario))
print("sueldo_usuario: ",type(sueldo_usuario))
print("usuario_activo: ",type(usuario_activo))

#aplicando asignación dinámica
nombre_usuario=34
print("-.-.-.-.-.-.-.-.")
print("nombre_usuario: ",type(nombre_usuario))
print("nombre_usuario es cadena? ", isinstance(nombre_usuario,str))

