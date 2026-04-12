numero = "42"
numeroRelleno = numero.zfill(5)
verificacion = numeroRelleno.endswith("2")

print(f"Número con relleno: {numeroRelleno}")
print(f"¿Termina en 2?: {verificacion}")

