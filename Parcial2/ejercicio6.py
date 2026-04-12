textoInicial = "Daniela"
ignorando = textoInicial.casefold()
textoResultante = ignorando.isalpha()

print(f"Original: {textoInicial}")
print(f"Texto normal: {ignorando}")
print(f"Verificación si está compuesto por carácteres alfabeticos: {textoResultante}")
