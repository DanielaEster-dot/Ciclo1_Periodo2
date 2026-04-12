textoInicial = "ING. Daniela"
textoCambiado = textoInicial.removeprefix("ING. ")
textoFinal = textoCambiado.upper()

print(f"Original: {textoInicial}")
print(f"Sin prefijo: {textoCambiado}")
print(F"Texto final: {textoFinal}")
