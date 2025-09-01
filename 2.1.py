def cifrado_cesar(texto, corrimiento):
    resultado = ""
    for caracter in texto:
        if caracter.isalpha():  # Si es una letra
            # Determinar si es mayúscula o minúscula
            base = ord('A') if caracter.isupper() else ord('a')
            # Aplicar corrimiento con módulo 26
            nuevo = (ord(caracter) - base + corrimiento) % 26 + base
            resultado += chr(nuevo)
        else:
            # Mantener caracteres que no son letras (espacios, números, etc.)
            resultado += caracter
    return resultado


# Programa principal
if __name__ == "__main__":
    texto = input("Ingrese el texto a cifrar: ")
    corrimiento = int(input("Ingrese el corrimiento (ej: 3): "))
    
    cifrado = cifrado_cesar(texto, corrimiento)
    print(f"Texto cifrado: {cifrado}")