PRECO_GASOLINA = 5.00
quantidade_de_litro = float(input('quantos litros voçe abasteceu?'))
valor = quantidade_de_litro * PRECO_GASOLINA
# troca o ponto pela vírgula na hora de mostrar
 #comentario de teste
print(f'Você gastou o total de R$ {valor:.2f}'.replace('.', ','))