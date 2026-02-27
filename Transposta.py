# Leitura das dimensões
n = int(input().strip())
m = int(input().strip())

# Leitura da matriz
matriz = []
for _ in range(n):
    linha = list(map(int, input().split()))
    matriz.append(linha)

# Cálculo e impressão da transposta
for j in range(m):
    for i in range(n):
        if i < n - 1:
            print(matriz[i][j], end=" ")
        else:
            print(matriz[i][j], end="")
    print()