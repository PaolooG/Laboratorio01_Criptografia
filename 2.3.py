#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
from scapy.all import rdpcap, ICMP, Raw

# ----------------------------
# Descifrado César
# ----------------------------
def caesar_decrypt(texto, corrimiento):
    res = []
    for ch in texto:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            res.append(chr((ord(ch) - base - corrimiento) % 26 + base))
        else:
            res.append(ch)
    return "".join(res)

# ----------------------------
# Heurística para elegir el mejor candidato
# ----------------------------
PALABRAS_COMUNES = {"hola", "mensaje", "secreto", "prueba", "actividad", "laboratorio"}

def score(texto):
    t = texto.lower()
    puntos = sum(3 for w in PALABRAS_COMUNES if w in t)
    # Bonus por proporción de vocales
    letters = sum(1 for c in t if c.isalpha())
    vowels = sum(1 for c in t if c in "aeiou")
    if letters > 0:
        puntos += vowels / letters
    return puntos

# ----------------------------
# Extraer mensaje del PCAP
# ----------------------------
def extract_text(pcap_file):
    pkts = rdpcap(pcap_file)
    chars = []
    for pkt in pkts:
        if pkt.haslayer(ICMP) and pkt[ICMP].type == 8 and pkt.haslayer(Raw):
            data = pkt[Raw].load
            if len(data) > 0:
                c = data[:1].decode(errors="ignore")
                chars.append(c)
    return "".join(chars)

# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Uso: sudo python3 {sys.argv[0]} archivo.pcapng")
        sys.exit(1)

    pcap_file = sys.argv[1]
    mensaje_cifrado = extract_text(pcap_file)

    if not mensaje_cifrado:
        print("No se pudo extraer ningún mensaje del PCAP.")
        sys.exit(2)

    print(f"[+] Mensaje capturado (cifrado): {repr(mensaje_cifrado)}\n")

    candidatos = {s: caesar_decrypt(mensaje_cifrado, s) for s in range(26)}

    # Elegir el mejor
    mejor_shift = max(candidatos, key=lambda s: score(candidatos[s]))

    print("=== Posibles descifrados ===")
    for s in range(26):
        if s == mejor_shift:
            print(f"\033[92mShift {s:2d}: {candidatos[s]}\033[0m")
        else:
            print(f"Shift {s:2d}: {candidatos[s]}")
