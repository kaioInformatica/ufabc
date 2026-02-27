# Leitura da operação
operacao = input().strip()

# Leitura da dimensão da matriz
N = int(input().strip())

soma = 0
quantidade = 0

# Leitura da matriz
for i in range(N):
    linha = list(map(int, input().split()))
    for j in range(N):
        if j < i:  # Elementos abaixo da diagonal principal
            soma += linha[j]
            quantidade += 1

# Cálculo do resultado
if operacao == 'S':
    resultado = soma
elif operacao == 'M':
    resultado = soma / quantidade

# Saída com uma casa decimal
print(f"{resultado:.1f}")
