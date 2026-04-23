try:
    entrada = input("Ingrese la cantidad: ")
    if entrada.strip() == "":
        print("Error: no ingresó ningún valor")
    else:
        cantidad= int (entrada)
    
    if cantidad < 0:
        print("Error: la cantidad no puede ser menor a 0")
    else:
        resto = cantidad % 100

        if resto == 0:
            resultado = cantidad
        else:
            resultado = cantidad + (100 - resto)

        print("Cantidad a almacenar:", resultado)

except ValueError:
    print("Error: debe ingresar un número válido")