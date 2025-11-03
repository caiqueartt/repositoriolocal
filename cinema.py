
PRECO_INTEIRA = 10.00
PRECO_MEIA = 5.00

quantidade_inteira = int(input('quantos ingresso de sessão inteira ?'))
quantidade_meia = int(input('quantos ingresso de sessão meia?'))

total_inteira = quantidade_inteira * PRECO_INTEIRA
total_meia = quantidade_meia * PRECO_MEIA

gasto_total = total_inteira + total_meia
print(f'OBRIGADO POR EFETUAR A COMPRA EM NOSSOS CANAIS FISICOS E GASTAR R${gasto_total} Reais nessa Noite e volte Sempre')

