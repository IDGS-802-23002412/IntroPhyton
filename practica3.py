range(11)
x = range (1,11)
print(type(x))

y = (1,11,1)

tabla = int(input("Ingrese el numero de la tabla de multiplicar que le gustaria saber: "))

for i in range (1,11,1):
    resultado = tabla * i
    print("{} x {} = {}".format(tabla,i,resultado))

