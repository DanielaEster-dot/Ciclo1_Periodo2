def tranformación_aplicada(texto, opcion):
    if opcion==1:
        return texto.upper()
    elif opcion==2:
        return texto.lower()
    elif opcion==3:
        return texto.capitalize()
    else:
        return "Opción inválida"
texto_usuario=input("Ingrese un texto:")
opcion_elegida=int(input("Seleccione una opción (1,2 o 3):"))
print("="*30)
print(tranformación_aplicada(texto_usuario, opcion_elegida))
print("="*30)