linha = input().split()
n = int(linha[0])
m = int(linha[1])

matriz = []
for i in range(n):
    linha = list(map(int, input().split()))
    matriz.append(linha)

menor = 999999999

for i in range(n):
    soma = 0
    for j in range(m):
        soma = soma + matriz[i][j]
    
    if soma < menor:
        menor = soma

print(menor)
