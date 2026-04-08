def transformar_y_contar(texto, opcion):
    if opcion==1:
        resultado=texto.upper()
    elif opcion==2:
        resultado=texto.lower()
    elif opcion==3:
        resultado=texto.capitalize()
    else:
        return "Opción inválida"
    cantidad=len(resultado)
    return f"Resultado: {resultado}, Cantidad de caracteres: {cantidad}"
frase=input("Ingrese texto:")
num=int(input("Elija una opción: (1: Mayúscula, 2: Minúscula, 3: Capitalizar)"))
print(transformar_y_contar(frase, num))
