#ejercicio3: Enviar datos según la opción elegida.
def transformartexto_enviarlo(texto, opcion):
   if opcion==1:
        return texto.upper()
   elif opcion==2:
        return texto.lower()
   elif opcion==3:
        return texto.capitalize()
   else:
        return "opción no válida"
   
frase=input("Igresar texto:")
num=int(input("Elija opción (1,2 o 3):"))
resultado_final=transformartexto_enviarlo(frase, num)
print(f"Resultado: {resultado_final}")
