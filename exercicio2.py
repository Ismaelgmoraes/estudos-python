corpo_cobra = [
    (10, 8),
    (9, 8),
    (8, 8),
    (7, 8)
]

#A coordenada X de cada segmento.
for indice in range(len(corpo_cobra)):
    print(f"X: {corpo_cobra[indice][0]:2}  | Y: {corpo_cobra[indice][1]:2} ")


#Percorra a cobra usando enumerate() e mostre:
#1. O número do segmento, começando em 1.
#2. A coordenada X.
#3. A coordenada Y.