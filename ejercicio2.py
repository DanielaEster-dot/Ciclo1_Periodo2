#Ejercicio2: transformar la palabra correspondiente (1,2 o 3)
def transformartexto(palabra,transformar):
    if transformar==1:
        resultado=palabra.upper()
    elif transformar==2:
        resultado=palabra.lower()
    elif transformar==3:
        resultado=palabra.capitalize()
    else:
        resultado="Opción inválida"
    print(f"El resultado es:{resultado}")
texto_usuario=input("Ingrese una palabra:")
opcion_usuario=int(input("Escribir un número (1:Mayúsucla, 2:Minúscula, 3: Capitalizar):"))
transformartexto(texto_usuario, opcion_usuario)
