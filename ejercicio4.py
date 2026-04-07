#Ejercicio4: transforma las palabras de una lista.
def transformar_lista(lista,palabras, opcion):
    lista_nueva=[]
    for palabra in lista_palabras:
        if opcion==1:
         lista_nueva.append(palabra.upper())
        elif opcion==2:
         lista_nueva.append(palabra.lower())
        elif opcion==3:
         lista_nueva.append(palabra.capitalize())
        else
         return "opción no válida"
palabras=["hola, "mundo", "cruel", "odio"]
num=int(input("Elija opción(1: Mayúscula, 2: Minúscula, 3: Capitalizar):"))
resultado=transformar_lista(palabras, num)
print(f("Lista original:{palabras}"))
print(f("Lista transformada: {resultado}"))
