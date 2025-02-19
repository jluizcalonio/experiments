nome = input('Digite seu nome: ').strip()
if nome == 'Ariel':
    print('Oi, amor! Te amo :)')
else:
    print(f'Olá, {nome}!')

import randomstuff
print('Lançando o dado...')
dado = print(random.randint(1, 6))
if dado == 1:
    print('Que merda, hein! Falha crítica!')
if dado == 2:
    print('Que bosta.')
if dado == 3:
    print('Meh.')
if dado == 4:
    print('Melhorando...')
if dado == 5:
    print('Boa!')
if dado == 6:
    print('Que sorte!')
