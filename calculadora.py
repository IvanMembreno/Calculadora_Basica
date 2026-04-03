from functools import reduce
nums = []

while True:
    print("\nCalculadora básica: ingrese el número de la opción" +
    "\n\t1. Sumar" +
    "\n\t2. Restar" +
    "\n\t3. Multiplicar" +
    "\n\t4. Dividir"
    "\n\t5. Salir")

    operacion = input("\nElija una opcion: ")

    # Suma
    if operacion == "1":
        nums.clear()
        print("\nMODO SUMA \n(Ingrese texto y enter para terminar de recibir numeros)\n")

        while True:
            num = input("Ingrese un numero: ")
            
            try:
                nums.append(int(num.replace(' ', '').replace('-', '').replace('+', '')))
            except:
                if len(nums) == 0:
                    print("por favor ingrese un valor válido")
                else:
                    print("programa finalizado, mostrando resultados")
                    break
        
        suma_total = reduce(lambda x, y: x + y, nums)

        print()
        print("-"*50)
        print("| La suma de " + " + ".join(str(n) for n in nums) + f" es de {suma_total}")
        print("-"*50)

    # Resta
    elif operacion == "2":
        nums.clear()
        print("\nMODO RESTA \n(Ingrese texto y enter para terminar de recibir numeros)\n")
        print("\tIMPORTANTE: el primer valor será un numero positivo, los siguientes serán negativos automaticamente")

        while True:
            num = input("\nIngrese un numero: ")
            
            try:
                numB = int(num.replace(' ', '').replace('-', '').replace('+', ''))

                if len(nums) == 0:
                    nums.append(numB)
                else:
                    nums.append(-numB)
            except:
                if len(nums) == 0:
                    print("por favor ingrese un valor válido")
                else:
                    print("programa finalizado, mostrando resultados")
                    break

        resta_total = reduce(lambda x, y: x + y, nums)
        
        print()
        print("-"*50)
        print("| La resta de " + " - ".join(str(n).replace('-', '') for n in nums) + f" es de {resta_total}")
        print("-"*50)

    # Multiplicacion
    elif operacion == "3":
        nums.clear()
        print("\nMODO MULTIPLICACION \n(Ingrese texto y enter para terminar de recibir numeros)\n")

        while True:
            num = input("Ingrese un numero: ")
            
            try:

                nums.append(int(num.replace(' ', '').replace('*', '').replace('-', '').replace('+', '')))
            except:
                if len(nums) == 0:
                    print("por favor ingrese un valor válido")
                else:
                    print("programa finalizado, mostrando resultados")
                    break

        producto_total = reduce(lambda x, y: x * y, nums)
        
        print()
        print("-"*50)
        print("| La resta de " + " * ".join(str(n) for n in nums) + f" es de {producto_total}")
        print("-"*50)

    # Division
    elif operacion == "4":
        nums.clear()
        continuar_operacion = True
        print("\nMODO DIVISION \n(Ingrese texto y enter para terminar de recibir numeros)\n")

        while True:
            num = input("Ingrese un numero: ")
            
            try:
                nums.append(int(num.replace(' ', '').replace('*', '').replace('-', '').replace('+', '')))
            except:
                if len(nums) == 0:
                    print("por favor ingrese un valor válido")
                else:
                    print("programa finalizado, mostrando resultados")
                    break

        cont = 0
        for item in nums:
            if nums[cont] == 0 and cont != 0:
                continuar_operacion = False
                break
            cont += 1

        if continuar_operacion == True:
            producto_total = reduce(lambda x, y: x / y, nums)
            
            print()
            print("-"*50)
            print("| La resta de " + " / ".join(str(n) for n in nums) + f" es de {producto_total}")
            print("-"*50)
        
        else:
            print("\n"+"¬"*50)
            print("| ERROR: división entre 0")
            print("¬"*50)

    # Terminando programa
    elif operacion == "5":
        print("\n" + "¬"*50)
        print("Programa finalizano")
        print("¬"*50)
        break

    else:
        print("\nOpción no válida")
    