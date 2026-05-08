palavra_secreta = "girafa".lower()
letras_acertadas = ["_"] * len(palavra_secreta)
tentativas = 6
letras_erradas = set()
letras_usadas = set()

# Desenho da forca dividido em 6 partes
forca = [
    """
     ------
     |    |
     |    
     |    
     |    
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |    
     |    
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |    |
     |    
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |   /|
     |    
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |    
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / 
     |
    ---
    """,
    """
     ------
     |    |
     |    O
     |   /|\\
     |   / \\
     |
    ---
    """
]

while tentativas > 0 and "_" in letras_acertadas:
    print(forca[6 - tentativas])  # Mostra o estado atual da forca
    print("Palavra:", " ".join(letras_acertadas))
    print("Letras erradas:", " ".join(sorted(letras_erradas)))
    palpite = input("Digite uma letra: ").lower()

    # Verifica se o palpite é válido
    if len(palpite) != 1 or not palpite.isalpha():
        print("Digite apenas uma letra válida.")
        continue

    if palpite in letras_usadas:
        print("Você já tentou essa letra.")
        continue

    letras_usadas.add(palpite)

    if palavra_secreta.count(palpite) > 0:  # Usando count()
        for index, letra in enumerate(palavra_secreta):
            if letra == palpite:
                letras_acertadas[index] = letra
    else:
        tentativas -= 1
        letras_erradas.add(palpite)
        print(f"Você errou! Restam {tentativas} tentativas.")

if "_" not in letras_acertadas:
    print(" ".join(letras_acertadas))
    print("Parabéns, você ganhou!")
else:
    print(forca[6])  # Mostra a forca completa
    print("Que pena, você perdeu. A palavra era:", palavra_secreta.upper())
