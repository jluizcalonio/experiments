import random

histórias = ['A barata virou rainha do mundo pós apocalíptico',
             'O cozinheiro fez carne assada no deserto',
             'A princesa deu à luz um jacaré',
             'Todos ficaram boquiabertos com o vulcão',
             'Gortrer pulou de paraquedas da montanha da nuvem']

personagens = ['Luter', 'Oloc', 'Mulnt', 'Alfred', 'Junter']

lugares = ['montanha', 'prédio', 'rua', 'escola', 'quarto']


def aleat(cat): # Para a função retornar um valor, use 'return'
    return random.choice(cat)

# Note que a função anterior 'aleat' não é necessária para este loop, só ilustrei o ponto anterior para mostrar o return
def loop(cat):
    ini = input('Aperte qualquer tecla para gerar o conteúdo aleatório')
    while True:
        print(random.choice(cat))
        resp = str(input('Continuar? [S/N]')).upper()[0]
        if resp == 'N':
            break

print('GERADOR DE NOMES DE PERSONAGENS')
loop(personagens)

print('GERADOR DE HISTÓRIAS')
loop(histórias)

print('GERADOR DE LUGARES')
loop(lugares)