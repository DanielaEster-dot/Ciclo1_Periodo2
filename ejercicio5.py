def validar_opcion(texto, numero):
    if numero==1 or numero==2 or numero==3:
        return f"Texto: {texto}. Opción {numero} es válida"
    else:
        return "Opción inválida"
    
mi_texto=input("Ingresar texto:")
mi_opcion=int(input("Ingrese un número:"))
resultado=validar_opcion(mi_texto, mi_opcion)
print (resultado)
