# Leitura da primeira linha
N, C, M = map(int, input().split())

# Leitura das figurinhas carimbadas
carimbadas = set(map(int, input().split()))

# Leitura das figurinhas compradas (pode ter repetidas)
compradas = set(map(int, input().split()))

# Contar quantas carimbadas ainda faltam
faltam = 0
for figurinha in carimbadas:
    if figurinha not in compradas:
        faltam += 1

# Saída
print(faltam)
