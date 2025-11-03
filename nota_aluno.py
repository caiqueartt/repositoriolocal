NOTA_CORTE = 5

nota_do_aluno = int(input('Qual Foi sua Nota ?'))
if nota_do_aluno >= NOTA_CORTE: 
    print(f'APROVADO ACIMA DE {NOTA_CORTE}')
else:
    print('REPROVADO')