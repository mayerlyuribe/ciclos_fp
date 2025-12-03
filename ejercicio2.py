while True:
    print("\n--- menu ---")
    print("1. Binario a Decimal")
    print("2. Hexadecimal a Decimal")
    print("3. Decimal a Binario")
    print("4. Decimal a Hexadecimal")
    print("5. Salir")
    
    opcion = input("Elige una opción (1-5): ")
    
    if opcion == "5":
        print("saliendo...")
        break
    
    if opcion == "1":
        binario = input("ingresa un número binario: ")
        
        valido = True
        for i in range(len(binario)):
            if binario[i] != "0" and binario[i] != "1":
                valido = False
                break
        
        if not valido:
            print("solo se permiten 0 y 1 en binario")
            continue
        
        decimal = 0
        potencia = len(binario) - 1
        
        for i in range(len(binario)):
            if binario[i] == "1":
                valor = 1
                for j in range(potencia):
                    valor = valor * 2
                decimal = decimal + valor
            potencia = potencia - 1
        
        print(f"binario {binario} = decimal {decimal}")
    
    elif opcion == "2":
        hexa = input("ingresa un número hexadecimal: ")
        hexa = hexa.upper()
        
        valido = True
        for i in range(len(hexa)):
            letra = hexa[i]
            if not ((letra >= "0" and letra <= "9") or 
                    (letra >= "A" and letra <= "F")):
                valido = False
                break
        
        if not valido:
            print("hexadecimal inválido")
            continue
        
        decimal = 0
        potencia = len(hexa) - 1
        
        for i in range(len(hexa)):
            letra = hexa[i]
            
            if letra >= "0" and letra <= "9":
                numero = int(letra)
            elif letra == "A":
                numero = 10
            elif letra == "B":
                numero = 11
            elif letra == "C":
                numero = 12
            elif letra == "D":
                numero = 13
            elif letra == "E":
                numero = 14
            elif letra == "F":
                numero = 15
            
            valor = 1
            for j in range(potencia):
                valor = valor * 16
            
            decimal = decimal + (numero * valor)
            potencia = potencia - 1
        
        print(f"hexadecimal {hexa} = decimal {decimal}")
    
    elif opcion == "3":
        numero = input("ingresa un número decimal: ")
        
        if not numero.isdigit():
            print("debe ser un número positivo")
            continue
        
        num = int(numero)
        
        if num == 0:
            binario = "0"
        else:
            temporal = num
            bits = []
            
            while temporal > 0:
                resto = temporal % 2
                bits.append(resto)
                temporal = temporal // 2
            
            binario = ""
            for i in range(len(bits)-1, -1, -1):
                binario = binario + str(bits[i])
        
        print(f"Decimal {num} = Binario {binario}")
    
    elif opcion == "4":
        numero = input("ingresa un número decimal: ")
        
        if not numero.isdigit():
            print("debe ser un número positivo")
            continue
        
        num = int(numero)
        
        if num == 0:
            hexa = "0"
        else:
            temporal = num
            digitos = []
            
            while temporal > 0:
                resto = temporal % 16
                digitos.append(resto)
                temporal = temporal // 16
            
            hexa = ""
            for i in range(len(digitos)-1, -1, -1):
                valor = digitos[i]
                if valor >= 0 and valor <= 9:
                    hexa = hexa + str(valor)
                elif valor == 10:
                    hexa = hexa + "A"
                elif valor == 11:
                    hexa = hexa + "B"
                elif valor == 12:
                    hexa = hexa + "C"
                elif valor == 13:
                    hexa = hexa + "D"
                elif valor == 14:
                    hexa = hexa + "E"
                elif valor == 15:
                    hexa = hexa + "F"
        
        print(f"decimal {num} = hexadecimal {hexa}")
    
    else:
        print("opción inválida. intenta de nuevo.")