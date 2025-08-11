import numpy as np
plantasyparqueaderos = np.zeros((8,5))  # Matriz 8x5
entrada = 0

while(entrada != "s"):
    print("BIENVENIDO AL PARKING DE MIGUELINHO")
    print("==========================================================================================")
    print("1. Visualizacion De Coches En Cada Planta, Si Esta En 1 Hay Coche Si Esta En 0 Esta Vacio")
    print("2. Aparcar")
    print("3. Sacar Coche")
    print("4. Plantas Libres")
    print("5. Planta Mas Vacia")
    print("6. Total Coches")
    print("7. Mantenimiento Planta")
    print("8. Porcentajes de Ocupacion")
    print("9. No Reservadas")
    print("==========================================================================================")
    entrada = input("Ingrese la opcion que desea ejecutar o s para salir:")
    print("entrada:", entrada)

    if (entrada == "s"):
        print("Saliendo Del Programa...")

    if (entrada == "1"):
        print(plantasyparqueaderos)

    if (entrada == "2"):
        planta = int(input("Ingrese El Numero De Planta Donde Desea Parquear: "))
        if (planta >= 1 and planta <= 8):
            if 0 in plantasyparqueaderos[planta-1]:
                print("Excelente, Planta: ", planta, "Tiene Un Espacio Libre: ")
                for i in range(5):
                    if (plantasyparqueaderos[planta-1, i] == 0):
                        plantasyparqueaderos[planta-1, i] = 1
                        break
            else:
                print("Planta Ocupada No Hay Espacios Libres Para Parquear: ")
        else:
            print("Numero De Planta Invalido")

    if (entrada == "3"):
        planta = int(input("Ingrese El Numero De Planta Donde Desea Sacar Un Coche: "))
        if (planta >= 1 and planta <= 8):
            if 1 in plantasyparqueaderos[planta-1]:
                for i in range(5):
                    if (plantasyparqueaderos[planta-1, i] == 1):
                        plantasyparqueaderos[planta-1, i] = 0
                        print("Vehículo Retirado De La Planta: ", planta)
                        break
            else:
                print("No Hay Vehiculos En Esa Planta")
        else:
            print("Numero De Planta Invalido")

    if (entrada == "4"):
        for p in range(8):
            libres = list(plantasyparqueaderos[p]).count(0)
            if libres > 0:
                print("Planta", p+1, "Tiene", libres, "Espacios Libres")

    if (entrada == "5"):
        vacios_por_planta = [list(plantasyparqueaderos[p]).count(0) for p in range(8)]
        planta_mas_vacia = vacios_por_planta.index(max(vacios_por_planta)) + 1
        print("La Planta Mas Vacia Es La Planta", planta_mas_vacia)

    if (entrada == "6"):
        total = int(np.sum(plantasyparqueaderos))
        print("Total De Coches En El Parking:", total)

    if (entrada == "7"):
        planta = int(input("Ingrese El Numero De Planta Para Mantenimiento"))
        if (planta >= 1 and planta <= 8):
            coches_a_mover = list(plantasyparqueaderos[planta-1]).count(1)
            plantasyparqueaderos[planta-1] = 0
            for _ in range(coches_a_mover):
                for p in range(8):
                    if p != planta-1 and 0 in plantasyparqueaderos[p]:
                        for i in range(5):
                            if (plantasyparqueaderos[p, i] == 0):
                                plantasyparqueaderos[p, i] = 1
                                break
                        break
            print("Planta", planta, "Vaciada Y Vehiculos Redistribuidos")
        else:
            print("Numero De Planta Invalido")

    if (entrada == "8"):
        for p in range(8):
            ocupados = list(plantasyparqueaderos[p]).count(1)
            porcentaje = (ocupados / 5) * 100
            print("Planta", p+1, ":", round(porcentaje, 2), "% ocupación")

    if (entrada == "9"):
        reservadas = {1, 4, 6, 8}
        for p in range(8):
            if (p+1) not in reservadas:
                coches = list(plantasyparqueaderos[p]).count(1)
                print("Planta", p+1, ":", coches, "Coches")
