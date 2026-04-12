palabraInicial = "CANTANDO"
palabraFormateada = palabraInicial.lower()
eliminacion = palabraFormateada.removesuffix("ando")
posicion_t = eliminacion.find("t")

print(f"Original: {palabraInicial}")
print(f"Texto en minúscula: {palabraFormateada}")
print(f"Corte del sufijo: {eliminacion}")
print(f"La letra t quedo en el índice: {posicion_t}")
