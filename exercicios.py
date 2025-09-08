cores = {"vermelho":"\033[0;31;41m",
         "branco":"\033[1;20;40m",
         "verde":"\033[0;31;42m",
         "amarelo":"\033[0;31;43m",
         "stop":"\033[m", }

Palavra = "geronimo".upper()


def PedirPalavra():
    palavraDigitada = input(f"{cores["branco"]}Digite uma frase com {len(Palavra)} Letras:{cores['stop']} \n").upper()

    while(len(palavraDigitada)>len(Palavra) or len(palavraDigitada)<len(Palavra)):
        print("\nPalavra não aceita, com - oi + caracteres: \n")
        palavraDigitada = input(f"{cores["branco"]}Digite uma frase com {len(Palavra)} Letras:{cores['stop']} \n").upper()    

    return palavraDigitada

def VerificaPalavra():
    letrasDigitadas = list(palavraDigitada)
    for letraDigitada,letraPalavra in enumerate(letrasPalavra):

        if  letrasDigitadas[letraDigitada] == letraPalavra:
            print(f"{cores["verde"]}{letrasDigitadas[letraDigitada]}{cores['stop']}",end=" ")

        elif letrasDigitadas[letraDigitada] in letrasPalavra:
            print(f"{cores["amarelo"]}{letrasDigitadas[letraDigitada]}{cores['stop']}",end=" ")

        else:
            print(f"{cores["vermelho"]}{letrasDigitadas[letraDigitada]}{cores['stop']}",end=" ")
    print("")

palavraDigitada = PedirPalavra()

letrasPalavra = list(Palavra)
letrasDigitadas = list(palavraDigitada)

while(Palavra != palavraDigitada):
    VerificaPalavra()
    palavraDigitada = PedirPalavra()
     
print(f"A palavra era: {cores["verde"]}{palavraDigitada}{cores['stop']}",end=" ")
