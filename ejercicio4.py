def tranformar_lista(lista_palabras, opcion):
    lista_nueva=[]
    for palabra in lista_palabras:
        if opcion==1:
            lista_nueva.append(palabra.upper())
        elif opcion==2:
            lista_nueva.append(palabra.lower())
        elif opcion==3:
         lista_nueva.append(palabra.capitalize())
        else:
            return"opción no válida"
    return lista_nueva

palabras=["Hola", "mundo", "Cielo", "majestuoso"]
print(f"lista original: {palabras}")
num=int(input("Elija una opción(1: Mayúscula, 2: Minúscula, 3: Capitalizar)"))
resultado=tranformar_lista(palabras, num)
print(f"Resultado: {resultado}")
