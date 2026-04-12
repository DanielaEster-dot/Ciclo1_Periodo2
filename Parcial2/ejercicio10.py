cadena = "Python2026"
verificar = cadena.isalnum()
if verificar:
    texto = cadena.lower().replace("2026", "")

    print(f"¿El texto es alfanumérico?: {verificar}")
    print(f"Texto final: {texto}")

    