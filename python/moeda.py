def leiadinheiro(msg):
    while True:
        entrada = input(msg).strip().replace(',', '.')
        try:
            valor = float(entrada)
            break
        except ValueError:
            print('\033[31mPreço INVÁLIDO\033[m')
    return valor
        
def aumentar(n=0, au=10):
    return n*(100+au)/100
def dobro(n=0):
    return 2*n
def metade(n=0):
    return n/2
def redução(n=0, re=10):
    return n*(100-re)/100
def moeda(preço=0, moeda='R$'):
    return f'{moeda}{preço:.2f}'.replace('.' , ',')
def resumo (num=0, au=10, re=10):
    print('-'*30)
    print('RESUMO DO VALOR'.center(30))
    print(f'Preço analisado: \t{moeda(num)}')
    print(f'Dobro do preço: \t{dobro(num)}')
    print(f'Metade do preço: \t{metade(num)}')
    print(f'Com {au}% de aumento: \t{aumentar(num, au)}')
    print(f'Com {re}% de redução: \t{redução(num, re)}')
    print('-'*30)

