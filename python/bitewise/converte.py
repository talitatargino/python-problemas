def converte_para_binario(n):
    if(n<=1):
        return str(n)
    else:
        return converte_para_binario(n>>1)+str(n & 1)

def main():
    n= int(input())
    print(converte_para_binario(n))
main()    