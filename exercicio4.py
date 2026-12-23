corpo_cobra = [
    (10, 8),
    (9, 8),
    (8, 8),
    (7, 8)
]

contador = 0

while contador < 5:
    print(f"{contador + 1}º passo:")

    cabeca_cobra = (
        corpo_cobra[0][0] + 1,
        corpo_cobra[0][1]
    )

    corpo_cobra.insert(0, cabeca_cobra)
    corpo_cobra.pop()

    print(corpo_cobra)

    contador += 1
#Agora vamos juntar três conhecimentos que você já adquiriu:
#1. while: repetir movimentos.
#2. insert(): adicionar a cabeça.
#3. pop(): remover a cauda.
#Faça a cobra andar cinco vezes para a direita, mantendo sempre quatro segmentos.

#Dica: a cada movimento, o X da cabeça aumenta uma unidade e o Y permanece igual.