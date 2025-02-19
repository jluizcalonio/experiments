# tutorial: https://www.youtube.com/watch?v=7-NFFf0ViBY

import random
from time import sleep

# INTRO
print('***** Bem-vindo(a) ao Gerador de Estórias! *****')
print('**************************************************')

# LISTAS
nomes = ['Farblergaster','Zorosto', 'Ugrer', 'Zako', 'Lumber', 'Chonker', 'Konek', 'Austrax', 'Xochilm', 'Xion']
origens = ['um lugar desconhecido', 'um castelo antigo', 'uma prisão', 'um pântano obscuro', 'um acampamento nômade',
           'um navio ancorado na costa', 'uma tribo estranha', 'uma fortaleza soturna', 'uma cidade subterrânea',
           'um vilarejo empobrecido', 'uma montanha distante', 'uma estalagem abandonada', 'um vulcão adormecido']
lugares = ['Pravatium', 'Tungville', 'Jojoker', 'Easterotopia', 'Shantytown', 'Pyvrit', 'Rostoka', 'Ull', 'Garia']
quests = ['buscar por muitos tesouros', 'enfrentar o duelista mais perigoso', 'roubar um tesouro mágico',
          'devolver a estátua viva ao templo', 'caçar um criminoso perigoso', 'derrubar um tirano',
          'buscar por um tomo antigo', 'encontrar uma criança perdida', 'roubar um item mágico',
          'desvendar novas tecnologias', 'decifrar um enigma mágico', 'capturar um ovo de grifo', 'matar um dragão',
          'ajudar seus familiares', 'fazer fortuna', 'destruir e saquear', 'sabotar um castelo', 'falar com uma bruxa',
          'caçar um animal lendário', 'assassinar um alvo importante', 'se juntar a um culto', 'iniciar um culto']
papeis = ['cavaleiro', 'alquimista', 'mago', 'caçador', 'comerciante', 'ladino', 'pintor', 'guerreiro', 'estudioso',
          'soldado', 'necromante', 'feiticeiro', 'bardo', 'colecionador']
nomesmerc = ['Bertrand', 'Russel', 'Olygaro', 'Constance', 'Dakot', 'Pyblyum', 'Severo', 'Ibyas', 'Onyo']
adjetivos = ['inescrupuloso', 'agressivo', 'beberrão', 'desastrado', 'competente', 'raivoso', 'impulsivo',
             'irascível', 'exigente', 'experiente', 'ganancioso', 'louco', 'curioso', 'corajoso', 'inteligente',
             'cauteloso', 'zombeteiro', 'introspectivo']
nomesf = ['Lucila', 'Cecilia', 'Ariadne', 'Maeva', 'Zyra', 'Arielad', 'Luka', 'Maddha', 'Vyka', 'Junea', 'Cetres']
papeisf = ['sacerdotisa', 'amazona', 'feiticeira', 'ladina', 'arqueira', 'comerciante', 'princesa', 'druida', 'vidente']
adjetivosf = ['experiente', 'exuberante', 'encantadora', 'perspicaz', 'eloquente', 'carismática', 'irreverente', 'misteriosa']
rumo = ['à glória', 'ao desconhecido', 'ao mistério', 'à escuridão', 'aos seus objetivos', 'à incerteza',
        'ao horizonte', 'às estradas']
finais1 = ['se deparou com uma surpresa desagradável...', 'acabou se perdendo em um labirinto...',
         'se deparou com um ser pouco amigável...', 'encontrou um obstáculo intrespassável...',
         'foi afetado por uma estranha magia desconhecida...', 'se deparou com um abismo impossível de atravessar...',
          'se envolveu em uma disputa local...']
adverbios =  ['veementemente', 'relutantemente', 'sem problemas', 'graciosamente', 'corretamente',
              'vagarosamente', 'rapidamente', 'pacientemente', 'impacientemente', 'ansiosamente',
              'odiosamente', 'indiferentemente', 'competentemente', 'parcialmente', 'completamente']

# RANDOM
randomnome = random.choice(nomes)
randomorigem = random.choice(origens)
randomlugares = random.choice(lugares)
randomquests = random.choice(quests)
randompapeis = random.choice(papeis)
randommerc = random.choice(nomesmerc)
randomadjmerc = random.choice(adjetivos)
randomadj = random.choice(adjetivos)
randomnomesf = random.choice(nomesf)
randompapeisf = random.choice(papeisf)
randomadjetivosf = random.choice(adjetivosf)
randomrumo = random.choice(rumo)
randomadv = random.choice(adverbios)
randomfinais1 = random.choice(finais1)

# ESTÓRIAS (VARIÁVEIS)
estoria = (f'Em tempos distantes, em um universo longínquo, havia um {randompapeis} {randomadj} chamado {randomnome}.\n'
           f'Ele partiu de {randomorigem} com a intenção de chegar em {randomlugares}, onde queria {randomquests}.\n'
           f'Para auxiliar em sua aventura, decidiu contratar um mercenário {randomadjmerc} chamado {randommerc}.\n'
           f'Os dois partiram em uma aventura rumo {randomrumo}.\n'
           f'Foi então que encontraram uma {randomadjetivosf} {randompapeisf} chamada {randomnomesf}.\n'
           f'Ela prometeu levá-los até seus destinos, e esta promessa, ela cumpriu {randomadv}.\n'
           f'Porém, chegando lá, o grupo {randomfinais1}')

# ESTÓRIA PT. 1 (PRINT)
print(estoria)

# INTERLÚDIO
print(' ')
print('As Nornes tecem os fios do destino...')
sleep(1)
print(' ')

# ESTÓRIA PT. 2 (VARIÁVEIS)
# Se deparou com uma surpresa desagradável ----WIP----
if randomfinais1 == 'se deparou com uma surpresa desagradável...':
    surpresa = ['perderam todos os seus itens no caminho', 'foram furtados sem perceber',
                'uma praga havia assolado a cidade',
                'bandidos os emboscaram ao chegarem', 'a cidade estava sob cerco']

    decisão = ['procurar por uma entrada secreta', 'pedir ajuda a um antigo e relutante aliado',
               'cavar um túnel até lá']

    print(f'Ao chegarem em {randomlugares}, perceberam que {random.choice(surpresa)}. Como uma tentativa de contornar \n'
          f'a situação, {randomnome} decide {random.choice(decisão)}')

# Acabou se perdendo em um labirinto
if randomfinais1 == 'acabou se perdendo em um labirinto...':
    labamb = ['ouviram sons ameaçadores e agonizantes', 'quase foram mortos por uma armadilha mortal',
              'encontraram corpos queimados', 'testemunharam um aventureiro solitário ser morto por uma armadilha']

    labdesafio = ['foram emboscados por um grupo de kobolds', 'se depararam com um necromante',
                  'encontraram um grupo de ladroões', 'foram perseguidos por um minotauro']

    print(f'Tudo parecia estranho e ameaçador. Enquanto tentavam encontrar o caminho,{random.choice(labamb)}. Após o susto, \n'
          f'não conseguiram tempo para descansar, pois logo depois, {random.choice(labdesafio)}.\n'
          f'Foi uma batalha difícil e {randomnome} quase pereceu, porém o grupo acabou seguindo em frente. \n'
          f'Após mais algumas horas caminhando pelos corredores ameaçadores do labirinto, viram ao longe uma luz \n'
          f'e perceberam que estavam de volta ao caminho rumo a {randomlugares}.')

# Se deparou com um ser pouco amigável
if randomfinais1 == 'se deparou com um ser pouco amigável...':
    print(' ')

# DESPEDIDA
print('**************************************************')
print('O que será que irá acontecer a partir daí?')
print('Boas aventuras!')
