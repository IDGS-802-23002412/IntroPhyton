import os

opcion = 0

def Suma (a,b):
    return a + b 

def Resta (a,b):
    return a - b

def Mult (a,b): 
    return a * b

def Division (a,b):
    return a / b


while opcion < 5:
    opcion =int(input("****Menu**** \n 1. Suma \n 2. Resta \n 3. Multiplicación \n 4. Division \n 5. Salir \n Seleccione una opcion: "))

    if opcion >= 1 and opcion <= 4: 
        a = int(input("Ingrese el numero a: "))
        b = int(input("Ingrese el numero b: "))

    if opcion == 1:
        print("La suma de {} + {} es igual a = {}".format(a,b,Suma(a,b)))

    elif opcion == 2:
        print("La resta de {} - {} es igual a = {}".format(a,b,Resta(a,b)))
    
    elif opcion == 3:
        print("La multiplicacion de {} * {} es igual a = {}".format(a,b,Mult(a,b)))
    
    elif opcion == 4:
        if b == 0:
            print("No se puede dividir entre 0.")
        else: 
            print("La division de {} / {} es igual a = {}".format(a,b,Division(a,b)))
    
    elif opcion == 5:
        print("Saliendo del programa")
    
    else:
        print("Esa opcion no es valida.")
    
    



