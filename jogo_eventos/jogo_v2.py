import random
import personagem

# 22:22

personagem = personagem.Personagem()
personagem.definir_nome_sexo()

# Listas de eventos para cada categoria e intensidade
eventos_neutros = ["Nada de especial aconteceu este ano.",
                   "Você encontrou uma moeda na rua.",
                   "Você teve um dia agradável no parque."]

eventos_ruins = ["Você ficou doente e sua constituição foi reduzida em 20 pontos.",
                 "Você sofreu um acidente e perdeu 30 pontos de constituição.",
                 "Um parente próximo faleceu, afetando sua psique e mente em -10 pontos cada."]

eventos_muito_ruins = ["Você foi vítima de um assalto e perdeu 50 pontos de constituição.",
                       "Você foi demitido do emprego e sua psique foi afetada em -20 pontos.",
                       "Sua casa foi destruída em um incêndio, afetando sua mente e psique em -30 pontos cada."]

eventos_infernais = ["Você foi possuído por um demônio e perdeu 80 pontos de constituição e 50 pontos de psique.",
                     "Você cometeu um assassinato e agora vive em constante medo e paranoia, afetando sua psique e mente em -70 pontos cada.",
                     "Você assinou um contrato com um demônio, ganhando poderes sobrenaturais mas tendo que pagar um preço terrível. Seu destino e espírito foram afetados em -50 pontos cada."]

eventos_bons = ["Você conseguiu um novo emprego, melhorando sua situação financeira e aumentando sua psique em 20 pontos.",
                "Você se apaixonou e encontrou a felicidade, aumentando sua psique e mente em 30 pontos cada.",
                "Você ganhou um prêmio por um trabalho bem feito, aumentando sua autoestima e sua psique em 40 pontos."]

eventos_muito_bons = ["Você ganhou na loteria e agora é rico, aumentando sua situação financeira e seu destino em 50 pontos cada.",
                      "Você salvou a vida de alguém e agora é considerado um herói, aumentando sua autoestima e seu espírito em 70 pontos cada.",
                      "Você teve um encontro com uma entidade divina que lhe deu um presente divino, aumentando seu espírito em 80 pontos."]

eventos_paradisiacos = ["Você foi levado ao paraíso e teve um vislumbre da verdadeira felicidade, aumentando todos os seus atributos em 100 pontos.",
                        "Você fez um pacto com um anjo e agora tem sua proteção, aumentando seu destino e espírito em 100 pontos cada.",
                        "Você se tornou um ser divino, transcendendo sua condição humana e aumentando todos os seus atributos em 150 pontos."]

# Ativar os eventos
def rolar_evento():
    categorias = ["Infernais", "Muito Ruins", "Ruins", "Neutros", "Bons", "Muito Bons", "Paradisíacos"]
    probabilidades = [5, 15, 35, 35, 35, 15, 5]
    categoria = random.choices(categorias, weights=probabilidades, k=1)
    categoria = random.choices(categorias, probabilidades)[0]

    if categoria == "Neutros":
        return categoria, None

    intensidades = ["Infernal", "Muito Ruim", "Ruim", "Paradisíaco", "Muito Bom", "Bom"]
    if categoria in ["Infernais", "Muito Ruins", "Ruins"]:
        probabilidades = [0.15, 0.35, 0.5]
    else:
        probabilidades = [0.15, 0.35, 0.5]
    intensidade = random.choices(intensidades, probabilidades)[0]

    return categoria, intensidade

# Loop principal do jogo
ano = 0
while True:
    # Incrementa o ano e verifica se um evento vai ocorrer
    ano = ano + 1
    if random.random() <= 0.65:
        rolar_evento()
