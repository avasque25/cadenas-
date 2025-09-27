"""Escribir un programa que pregunte al usuario la fecha de su 
   nacimiento en formato dd/mm/aaaa y muestra por pantalla, el día, 
   el mes y el año. Adaptar el programa anterior para que también 
   funcione cuando el día o el mes se introduzcan con un solo 
   carácter."""
fecha = input("Introduce tu fecha de nacimiento (dd/mm/aaaa): ")
dia, mes, año = fecha.split("/")
print(f"Día: {dia.zfill(2)}")
print(f"Mes: {mes.zfill(2)}")
print(f"Año: {año.zfill(4)}")