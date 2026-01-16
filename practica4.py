lista = []
repetidos = {}
contador = 0

while contador < 20:
    num = int(input(f"Ingrese el numero {contador + 1}: "))
    lista.append(num)

    if num in repetidos:
        repetidos[num] += 1
    else:
        repetidos[num] = 1

    contador += 1

lista.sort()

pares = []
impares = []

i = 0
while i < len(lista):
    if lista[i] % 2 == 0:
        pares.append(lista[i])
    else:
        impares.append(lista[i])
    i += 1

cantidad_repetidos = 0
for veces in repetidos.values():
    if veces > 1:
        cantidad_repetidos += 1


print("Lista ordenada:")
print(lista)

print("Pares:")
print(pares)

print("Impares:")
print(impares)

print("Cantidad de numeros que se repiten:", cantidad_repetidos)

print("Veces que se repitio cada nummero:")
for num, veces in repetidos.items():
    if veces > 1:
        print(f"El {num} se repitio {veces} veces")
