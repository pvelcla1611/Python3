pizza = input("¿Quieres una pizza vegetariana? (si/no): ")

if pizza == "si":
    print("1. Pimiento")
    print("2. Tofu")
    opcion = input("Elige un ingrediente: ")

    if opcion == "1":
        ingrediente = "Pimiento"
    else:
        ingrediente = "Tofu"

    print("Pizza vegetariana")

else:
    print("1. Peperoni")
    print("2. Jamón")
    print("3. Salmón")
    opcion = input("Elige un ingrediente: ")

    if opcion == "1":
        ingrediente = "Peperoni"
    elif opcion == "2":
        ingrediente = "Jamón"
    else:
        ingrediente = "Salmón"

    print("Pizza no vegetariana")

print("Ingredientes: Mozzarella, tomate y", ingrediente)