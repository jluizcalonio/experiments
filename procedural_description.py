from random import choice
objetos = ['facas', 'cadeiras', 'espelhos', 'machados', 'cabides', 'mesas', 'cetros', 'tacapes', 'bastões', 'lanças',
           'dentes', 'rodas', 'casacos', 'túnicas']
objetos_materiais = ['de ferro', 'de ouro', 'de madeira', 'de diamante', 'de ossos', 'de aço', 'de cobre', 'de latão',
                     'de carvão', 'de ferro e madeira', 'de arenito', 'de mármore', 'de urânio', 'de jade']

formas = ['quadrados', 'losangos', 'espirais', 'triângulos', 'tetraedros', 'pentágonos', 'círculos', 'esferas',
          'estrelas', 'linhas curvas', 'linhas retas', 'pontilhados']
formas_cores = ['vermelhos', 'azuis', 'brancos', 'pretos', 'verdes', 'cinza', 'lilás', 'ciano']

animais = ['cães', 'gatos', 'tubarões', 'panteras', 'raposas', 'ursos', 'lobos', 'tigres', 'leões', 'capivaras',
           'pandas', 'macacos', 'micos', 'bicho-preguiça', 'camundongos', 'golfinhos', 'ratos', 'linces']
animais_acoes = ['acasalando', 'mordendo', 'se escondendo', 'se alimentando', 'brincando', 'dormindo', 'fugindo',
                 'saltitando', 'morrendo']
pessoas = ['soldados', 'bruxas', 'cozinheiros', 'médicos', 'professores']
pessoas_acoes = ['conversando', 'lendo', 'rezando']
acoes_genericas = ['morrendo', 'parados', 'saltitando']

escolha_lista = choice([objetos, formas, animais, pessoas])
lista_escolha_primaria = choice(escolha_lista)

# Estrutura:
# Começa descrevendo o elemento principal
elemento_secundario = choice([True, False])

escolha_lista_sec = choice([objetos, formas, animais, pessoas])
lista_escolha_secundaria = choice(escolha_lista_sec)

def escolha_secundaria(escolha):
    if escolha in objetos:
        complemento_sec = choice(objetos_materiais)
    elif escolha in formas:
        complemento_sec = choice(formas_cores)
    elif escolha in animais:
        complemento_sec = choice(animais_acoes)
    else:
        complemento_sec = choice(pessoas_acoes)
    return f'{escolha} {complemento_sec}'

verbo_sec = choice(['rodeados por', 'flanqueados por', 'em oposição a'])
def descrever(escolha_primaria):
    qualidade = choice(['lendária', 'grandiosa', 'ótima', 'boa', 'mediana', 'ruim', 'péssima', 'traste', 'lixo'])
    if qualidade == 'lendária':
        qualidade = 'Esta obra envolve completamente seus sentidos, capturando sua alma.'
    elif qualidade == 'grandiosa':
        qualidade = 'Esta obra certamente foi criada por um mestre, tamanha sua qualidade.'
    elif qualidade == 'ótima':
        qualidade = 'Um ótimo exemplo de arte está a sua frente.'
    elif qualidade == 'boa':
        qualidade = 'Uma obra agradável ao seu senso estético.'
    elif qualidade == 'mediana':
        qualidade = 'Uma obra de qualidade mediana.'
    elif qualidade == 'ruim':
        qualidade = 'Quem criou esta obra de arte não sabia muito bem o que estava fazendo.'
    elif qualidade == 'péssima':
        qualidade = 'De qualidade duvidosa, esta "arte" não foi feita por alguém habilidoso.'
    elif qualidade == 'traste':
        qualidade = 'Arte feita por um amador sem talento.'
    else:
        qualidade = 'Uma abominação em termos de qualidade técnica, o mais inferior possível.'
    if escolha_primaria in objetos:
        if elemento_secundario == True:
            descricao = f'{escolha_primaria} ' \
                        f'{choice(objetos_materiais)} ' \
                        f'{verbo_sec} ' \
                        f'{escolha_secundaria(lista_escolha_secundaria)}'
        else:
            descricao = f'{escolha_primaria} {choice(objetos_materiais)}'
    elif escolha_primaria in formas:
        if elemento_secundario == True:
            descricao = f'{escolha_primaria} ' \
                        f'{choice(formas_cores)} ' \
                        f'{verbo_sec} ' \
                        f'{escolha_secundaria(lista_escolha_secundaria)}'
        else:
            descricao = f'{escolha_primaria} {choice(formas_cores)}'
    elif escolha_primaria in animais:
        if elemento_secundario == True:
            descricao = f'{escolha_primaria} ' \
                        f'{choice(animais_acoes)} ' \
                        f'{verbo_sec} ' \
                        f'{escolha_secundaria(lista_escolha_secundaria)}'
        else:
            descricao = f'{escolha_primaria} {choice(animais_acoes)}'
    else:
        if elemento_secundario == True:
            descricao = f'{escolha_primaria} ' \
                        f'{choice(pessoas_acoes)} ' \
                        f'{verbo_sec} ' \
                        f'{escolha_secundaria(lista_escolha_secundaria)}'
        else:
            descricao = f'{escolha_primaria} {choice(pessoas_acoes)}'
    estilo = choice(['expressionista', 'realista', 'impressionista'])
    mood = choice(['tristeza', 'alegria', 'saudade'])
    if mood == 'tristeza':
        tema = choice(['a perda de um ente querido',
                       'o mistério da morte',
                       'a distância de um amor',
                       'solidão',
                       'a depressão e suas consequências devastadoras',
                       'a separação de um amor perdido'])
    elif mood == 'saudade':
        tema = choice(['a amargura da solidão',
                       'a perda de um amor',
                       'a morte de um familiar',
                       'lugares longínquos',
                       'viagens a lugares distantes',
                       'separação',
                       'a nostalgia de tempos que já se foram'])
    elif mood == 'alegria':
        tema = choice(['a vitória sobre os inimigos',
                       'um futuro brilhante',
                       'o júbilo familiar',
                       'a satisfação em dominar uma habilidade',
                       'a celebração por estar vivo'])
    magia_bool = choice([True, False])
    magia = choice(['astral', 'fogo', 'natural', 'necromancia', 'infernal', 'terra', 'ar'])
    if magia_bool == True:
        if magia == 'astral':
            magia = 'Você sente algo profundamente desconcertante ao contemplar esta obra.'
        elif magia == 'fogo':
            if tema == 'a vitória sobre os inimigos':
                magia = 'E sente que na próxima batalha, a vitória será sua.' 
            else:
                magia = 'Você sente seu coração queimar ao contemplar esta obra.'
        elif magia == 'natural':
            if tema == 'a depressão e suas consequências devastadoras':
                magia = 'Porém, enquanto contempla, você sente toda sua tristeza se esvaindo.'
            else:
                magia = 'Você sente o cheiro da floresta ao continuar olhando para esta obra.'
        elif magia == 'necromancia':
            if tema == 'o mistério da morte':
                magia = 'Em seu âmago, você sente que entendeu alguma coisa sobre os mistérios da vida e da morte.'
            else:
                magia = 'Você sente sua força vital se esvaindo enquanto contempla esta obra.'
        elif magia == 'infernal':
            magia = 'Você sente impulsos perturbadores ao olhar para esta obra.'
        elif magia == 'terra':
            magia = 'Você sente que pode alcançar as profundezas da terra ao contemplar esta obra.'
        else:
            magia = 'Você se sente aéreo ao contemplar esta obra por mais tempo.'
    else:
        magia = "".strip()
    return f'{descricao.capitalize()}, estilo {estilo}. \n' \
           f'{qualidade} \n' \
           f'Você sente {mood} ao observá-la. \n' \
           f'Ao olhar mais de perto, você percebe que esta obra é sobre {tema}. \n' \
           f'{magia}'



print(descrever(lista_escolha_primaria))
    # Objeto, forma ou seres
        # Lista de objetos
            # Lista de materiais
        # Lista de formas
#           Lista de cores
#       Lista de seres
#           Animais - Escolha uma:
#               Ações de animais
#                   Lista de ações de animais
#               Ações genéricas
#                   Lista de ações genéricas
#           Pessoas - Escolha uma:
#               Ações de pessoas
#                   Lista de ações de pessoas
#               Ações genéricas
#                   Lista de ações genéricas
# Booleano: há elemento secundário?
    # Não
    # Sim
        # Escolha um: Objeto, forma ou ser
            # Se objeto
                # Lista de materiais
            # Se forma
                # Lista de cores
            # Se ser
                # Se animal - Escolha:
                    # Ações de animais
                    # Ações genéricas
