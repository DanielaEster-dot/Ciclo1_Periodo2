archivo = "ING. Daniela.txt"
remover = archivo.removesuffix(".txt")
removerPrefijo = remover.removeprefix("ING. ")
resultado = removerPrefijo.lower()

print(f"Original: {archivo}")
print(f"Texto final: {resultado}")

