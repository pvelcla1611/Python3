edad = int(input("Introduce tu edad: "))

if edad < 4:
    print("Entrada gratis")
elif edad <= 18:
    print("La entrada cuesta 5 euros")
else:
    print("La entrada cuesta 10 euros")