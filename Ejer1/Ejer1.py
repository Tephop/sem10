from Cajero import Cajero
c=Cajero() 

while True:
    print("Bienvenidos al sistema del cajero\n")
    print("1. Consultar saldo")
    print("2. Despositar dinero")
    print("3. Retirar dinero")
    print("4. Salir\n")

    while True:
        opc=input("Ingrese una opcion: ")

        if opc in ("1","2","3","4"):break
        else: print("ERROR. Opcion no valida.\n")

    match opc:
        case "1": print("\nSaldo disponible es S/", c.consultar())
        case "2": c.depositar(0)
        case "3": c.retirar(0)
        case "4": quit() #exit()

    while True:
        conti=input("\n¿Deseas continuar? (s/n): ")
        if conti in ("s","n"):break
        else: print("ERROR. Solo se permite 's' o 'n'.")

    if (conti =="n"):break
    print()