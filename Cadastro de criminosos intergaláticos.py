pergunta = 'S'
tot = totidade = medidade = 0
listacriminosos = []
listamul = []
criminoso = {}
print(f'    CADASTRO DE CRIMINOSOS INTERGALÁTICOS')
while pergunta == 'S':
    criminoso[tot] = {}

    criminoso[tot]['nome'] = str(input('Nome: ')) # NOME

    criminoso[tot]['sexo'] = str(input('Sexo: [M/F] ')).strip().upper() # SEXO
    while criminoso[tot]['sexo'] not in 'MmFf': # Msg de erro
        print('ERRO. Digite apenas M ou F.')
        criminoso[tot]['sexo'] = str(input('Sexo: [M/F] ')).strip().upper()

    criminoso[tot]['idade'] = int(input('Idade: ')) # IDADE

    criminoso[tot]['crime'] = str(input('Crime: '))  # CRIME

    totidade += criminoso[tot]['idade'] # TOTAL DAS IDADES

    if criminoso[tot]['sexo'] == 'F': # ADICIONANDO NA LISTA DE MULHERES
        listamul.append(criminoso[tot]['nome'])

    tot += 1 # ADICIONANDO TOTAL DE CADASTRADOS

    pergunta = str(input('Quer continuar? [S/N] ')).strip().upper() # PERGUNTA
    while pergunta not in 'SsNn':
        print('ERRO. Digite apenas S ou N.')
        pergunta = str(input('Quer continuar? [S/N] ')).strip().upper()

print('-=' * 30) # Total
print(f'Total de criminosos cadastrados: {tot}')
print('--' * 30) # Média de idade
medidade = totidade / tot
print(f'Média de idade: {medidade}')
print('--' * 30) # Lista das pessoas cadastradas
print('Criminosos cadastrados:')
for c in range(0, tot):
    listacriminosos.append(criminoso[c])
    print(f'| {listacriminosos[c]["nome"]} |\n'
          f'Sexo: {listacriminosos[c]["sexo"]}\n'
          f'Idade: {listacriminosos[c]["idade"]}\n'
          f'Crime: {listacriminosos[c]["crime"]}\n'
          ,end=' ')
print(' ')
print('--' * 30) # Mulheres
print('Mulheres cadastradas: ')
for c in range(0, len(listamul)):
    print(f'| {listamul[c]} |', end=' ')