#ALESSANDRA JUAREZ
#COMPROBACION DE EXAMEN

#DATOS DEL ESTUDIANTE
nombre="Alessandra Juarez"
p= 98
mp=True
a=True
#DATOS_INSTITUCIONALES
er=nombre
ro=nombre
aA = ["Alessandra Juarez", "Carlos Mendez", "Ana Ruiz"]

#VALIDACIONES
pv=p>=75
ev=mp and a
mr=er is ro
au=nombre in aA

#RESULTADOS
print("Promedio Valido:" ,pv)
print("Estado de cuenta y activo:", ev)
print("¿Es el mismo registro oficial?:", mr)
print("¿Esta en la lista de autorizados?:", au  )

#VALIDACION FINAL COMBINADA
pp=pv and ev and mr  and au
print("¿Puede presentar el examen final?", pp)