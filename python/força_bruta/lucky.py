def gerar(s, quatro, sete, tamanho):
    global resposta

    if len(s) == tamanho:
        if quatro == sete:
            x = int(s)

            if x >= n and x < resposta:
                resposta = x
        return

    gerar(s + '4', quatro + 1, sete, tamanho)
    gerar(s + '7', quatro, sete + 1, tamanho)


n = int(input())
resposta = float('inf')
for tamanho in range(2, 13, 2):
    gerar('', 0, 0, tamanho)
print(resposta)