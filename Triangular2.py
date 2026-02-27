import sys

def main():
    n = int(sys.stdin.readline())
    
    triangular_superior = True
    triangular_inferior = True
    
    for i in range(n):
        linha = list(map(int, sys.stdin.readline().split()))
        
        for j in range(n):
            if i > j and linha[j] != 0:
                # Elemento abaixo da diagonal
                triangular_superior = False
            if i < j and linha[j] != 0:
                # Elemento acima da diagonal
                triangular_inferior = False
    
    if triangular_superior and triangular_inferior:
        print("SIM: DIAGONAL")
    elif triangular_superior:
        print("SIM: SUPERIOR")
    elif triangular_inferior:
        print("SIM: INFERIOR")
    else:
        print("NAO")

if __name__ == "__main__":
    main()