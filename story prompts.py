import random
nomesgrupo = ['Battle Brothers', 'Reavers', 'Death Dealers', 'Blackguards', 'Song Heroes']

nomesmembros1 = ['Berthrold', 'Berthrand', 'Foykolk', 'Avar', 'Urik']
nomesmembros2 = ['Agar', 'Ivar', 'Igor', 'Yurik', 'Yarridan']
nomesmembros3 = ['Mithell', 'Karl', 'Kaster', 'Olak', 'Orleg']
nomesmembros4 = ['Konig', 'Hans', 'Nonias', 'Warthold', 'Ulthred']
nomesmembros5 = ['Polak', 'Lyort', 'Sven', 'Thorismund', 'Tyrfel']

fatosbons = ['ganharam batalhas', 'assassinaram diversos alvos importantes', 'conseguiram entregar todas as mercadorias',
             'realizaram travessias perigosas', 'cumpriram missões cruciais']
fatosbons2 = ['foram patrocinados por um nobre', 'encontraram tesouros valiosos', 'se tornaram os favoritos do povo',
              'aniquilaram seus concorrentes', 'caçaram as bestas que assolavam as cidades e vilarejos']
fatosruins = ['perderam batalhas', 'falharam em assassinar alvos', 'perderam mercadorias',
              'tiveram os mantimentos roubados', 'ficaram doentes']
fatosruins2 = ['se tornaram inimigos de uma casa real', 'se tornaram inimigos públicos', 'se tornaram refugiados',
               'foram constantemente perseguidos por necromantes', 'nunca se igualaram a seus concorrentes']

finaisbons = ['alcançaram a glória e a fama', 'se tornaram membros permanentes do conselho do reino',
              'formaram uma guilda bem-sucedida de mercenários', 'se tornaram semi-deuses imortais',
              'conseguiram se aposentar e viver uma vida tranquila']
finaisruins = ['foram emboscados e mortos', 'caíram no esquecimento e na miséria', 'se tornaram cativos e apodreceram na prisão',
               'foram amaldiçoados e se tornaram zumbis', 'foram queimados vivos por fanáticos religiosos']

pergunta = 'S'

while pergunta == 'S':
    print(f'Durante sua existência, o grupo de mercenários {random.choice(nomesgrupo)} passou por diversas experiências.'
          f'\nO grupo era formado por {random.choice(nomesmembros1)}, {random.choice(nomesmembros2)}, {random.choice(nomesmembros3)}, '
          f'{random.choice(nomesmembros4)} e {random.choice(nomesmembros5)}.'
          f'\nEm seus momentos definitivos, eles ', end='')
    dice = random.randint(1, 6)
    if dice <= 3:
        print(f'{random.choice(fatosruins)} e {random.choice(fatosruins2)}.')
        print(f'Após esses e muitos outros infortúnios, o destino deles não foi nada bom: '
              f'{random.choice(finaisruins)}.')
    else:
        print(f'{random.choice(fatosbons)} e {random.choice(fatosbons2)}.')
        print(f'Após grandes sucessos, o destino deles não poderia ter sido melhor: '
              f'{random.choice(finaisbons)}.')
    print(' ')
    pergunta = str(input('Quer gerar outra história? [S/N]')).strip().upper()
print('FINALIZANDO PROGRAMA...')