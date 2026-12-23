corpo_cobra = [
    (10, 8),
    (9, 8),
    (8, 8),
    (7, 8)
]

for posicao, (x,y) in enumerate(corpo_cobra, start=1):
    print(f"segmento {posicao:2} | X: {x:2} | Y: {y:2}")
#Percorra a cobra usando enumerate() e mostre:
#1. O número do segmento, começando em 1.
#2. A coordenada X.
#3. A coordenada Y.
#Saída esperada:
#Segmento 1 | X: 10 | Y: 8
# 2 | X:  9 | Y: 8
# 3 | X:  8 | Y: 8
#Segmento 4 | X:  7 | Y: 8