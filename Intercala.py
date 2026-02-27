import sys

def main():
    input = sys.stdin.read
    data = input().split()
    
    q1 = int(data[0])
    q2 = int(data[1])
    
    # Leitura dos vetores
    V1 = list(map(int, data[2:2+q1]))
    V2 = list(map(int, data[2+q1:2+q1+q2]))
    
    i = j = 0
    Vr = []
    
    # Intercalação (Merge)
    while i < q1 and j < q2:
        if V1[i] <= V2[j]:
            Vr.append(V1[i])
            i += 1
        else:
            Vr.append(V2[j])
            j += 1
    
    # Adiciona elementos restantes
    while i < q1:
        Vr.append(V1[i])
        i += 1
    
    while j < q2:
        Vr.append(V2[j])
        j += 1
    
    # Impressão do resultado
    print("\n".join(map(str, Vr)))

if __name__ == "__main__":
    main()
