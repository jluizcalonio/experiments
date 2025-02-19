import random
animais = ['ovelha', 'cavalo', 'bode', 'tigre', 'leão', 'macaco', 'cobra', 'escorpião', 'tubarão', 'touro', 'águia']
pergunta = 'S'

print('{:^40}'.format(' GERADOR DE OMNISAURO ')) # Centralizar o título
while pergunta == 'S':
    traseira = random.choice(animais)
    torso = random.choice(animais)
    frente = random.choice(animais)
    cabeça = random.choice(animais)
    print('-=' * 20)
    print(f'Traseira: {traseira}\n'
          f'Torso: {torso}\n'
          f'Frente: {frente}\n'
          f'Cabeça: {cabeça}')
    print('-=' * 20)
    pergunta = str(input('Quer gerar mais um prompt? [S/N] ')).strip().upper()
    while pergunta != 'S' and pergunta != 'N':
        pergunta = str(input('ERRO. Quer gerar mais um prompt? [S/N] ')).strip().upper()
print('-=' * 20)
print('FINALIZANDO GERADOR DE OMNISAURO. BOM DESENHO.')