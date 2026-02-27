# Leitura do tamanho do vetor
N = int(input().strip())

# Leitura dos elementos do vetor
V = []
while len(V) < N:
    V.extend(map(int, input().split()))

# Criando um dicionário para armazenar a primeira ocorrência de cada número
primeira_ocorrencia = {}
for i, valor in enumerate(V):
    if valor not in primeira_ocorrencia:
        primeira_ocorrencia[valor] = i

# Leitura da quantidade de buscas
M = int(input().strip())

# Processamento das buscas
for _ in range(M):
    numero = int(input().strip())
    if numero in primeira_ocorrencia:
        print(primeira_ocorrencia[numero])
    else:
        print(-1)
