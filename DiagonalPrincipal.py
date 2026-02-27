# Leitura da operação
operacao = input().strip()

# Leitura da dimensão da matriz
N = int(input().strip())

soma = 0

# Leitura da matriz e cálculo da diagonal principal
for i in range(N):
    linha = list(map(int, input().split()))
    soma += linha[i]  # elemento da diagonal principal

# Cálculo do resultado
if operacao == 'S':
    resultado = soma
elif operacao == 'M':
    resultado = soma / N

# Saída com uma casa decimal
print(f"{resultado:.1f}")