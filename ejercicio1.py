"""Escribir un programa que pregunte el nombre del usuario en la
   consola y un número entero e imprima por pantalla en líneas
   distintas el nombre del usuario tantas veces como el número
   introducido"""

nombre= input("intrduce tu nombre:")

numero= int(input("introduce un numero entero:"))

for i in range(numero):
    print(nombre)