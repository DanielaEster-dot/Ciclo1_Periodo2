def transformar_en_orden(texto, lista_opciones):
    resultado=texto
    for opcion in lista_opciones:
        if opcion==1:
            resultado=resultado.upper()
        elif opcion==2:
            resultado=resultado.lower()
        elif opcion==3:
            resultado=resultado.capitalize()
    return resultado
frase_inicio=input("Ingresar texto incial:")
opciones=[1,2,3]
resultado_final= transformar_en_orden(frase_inicio, opciones)
print(f"Texto final {opciones}: {resultado_final}")

