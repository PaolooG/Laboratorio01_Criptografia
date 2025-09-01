from scapy.all import IP, ICMP, sr1, Raw

def enviar_icmp_string(destino, texto):
    """
    Envía un ICMP Echo Request por cada carácter en el string.
    Cada paquete lleva un payload de 48 bytes:
    - El primer byte es el carácter.
    - Los demás son relleno (espacios).
    """
    for i, caracter in enumerate(texto, start=1):
        # Construir payload de 48 bytes (1 char + 47 espacios)
        payload = (caracter + " " * 47).encode()

        print(f"\n>>> Enviando carácter {i}: '{caracter}'")
        paquete = IP(dst=destino)/ICMP(seq=i)/Raw(load=payload)
        respuesta = sr1(paquete, timeout=2, verbose=0)

        print("Sent 1 packets")
        

        if respuesta:
            print("=== Respuesta Recibida ===")
            
        else:
            print("(No se recibió respuesta)")

if __name__ == "__main__":
    destino = input("Ingrese la IP destino (ej: 8.8.8.8): ")
    texto = input("Ingrese el texto a enviar: ")
    enviar_icmp_string(destino, texto)