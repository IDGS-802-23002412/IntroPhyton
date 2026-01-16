a = int(input("Ingresa un numero: "))
b = int(input("Ingresa un numero: "))

resultado = 0
x = 0 
suma = ""


while x < b:

    resultado += a 
    suma += str(a)

    if x < b - 1:
        suma += " + "
    x += 1
    

print(suma, "=" , resultado)
