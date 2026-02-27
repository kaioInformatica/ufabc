import sys

def main():
    n = int(sys.stdin.readline())
    
    # Flag para verificar se é triangular superior
    triangular_superior = True
    
    for i in range(n):
        linha = list(map(int, sys.stdin.readline().split()))
        
        # Verifica apenas elementos abaixo da diagonal principal (i > j)
        for j in range(i):
            if linha[j] != 0:
                triangular_superior = False
        
    if triangular_superior:
        print("SIM")
    else:
        print("NAO")

if __name__ == "__main__":
    main()