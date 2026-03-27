# Ejercicio1: Función de convertir el texto
def transformar_texto(texto,opcion):
    if opcion==1:
        return texto.upper()
    elif opcion==2:
        return texto.lower()
    elif opcion==3:
        return texto.capitalize()
    else:
        return "opción no válida"
    
frase=input("Intoducir texto:")
print("Opciones: 1(Mayúsucula), 2(Minúscula), 3(Capitalizar)")
try:
    seleccion=int(input("Elija una opción"))
    print(f"Resultado: {transformar_texto(frase,seleccion)}")
except ValueError:
    print("Error:Ingresar un dato válido")

