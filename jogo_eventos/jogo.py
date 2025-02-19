import random


class Personagem:
    def __init__(self, constituicao, psique, mente, destino, espirito):
        self.constituicao = constituicao
        self.psique = psique
        self.mente = mente
        self.destino = destino
        self.espirito = espirito

    def reduzir_atributo(self, atributo, valor):
        # reduz o valor do atributo passado como parâmetro
        if atributo == "constituicao":
            self.constituicao -= valor
        elif atributo == "psique":
            self.psique -= valor
        elif atributo == "mente":
            self.mente -= valor
        elif atributo == "destino":
            self.destino -= valor
        elif atributo == "espirito":
            self.espirito -= valor

    def aumentar_atributo(self, atributo, valor):
        # aumenta o valor do atributo passado como parâmetro
        if atributo == "constituicao":
            self.constituicao += valor
        elif atributo == "psique":
            self.psique += valor
        elif atributo == "mente":
            self.mente += valor
        elif atributo == "destino":
            self.destino += valor
        elif atributo == "espirito":
            self.espirito += valor

    def verificar_estado(self):
        # verifica se o personagem ainda está vivo e se não está em estado vegetativo ou loucura
        if self.constituicao <= 0:
            print("Personagem morreu.")
            return False
        elif self.psique <= 0:
            print("Personagem ficou louco.")
            return False
        elif self.mente <= 0:
            print("Personagem entrou em estado vegetativo.")
            return False
        else:
            return True

    def mostrar_atributos(self):
        # mostra os atributos do personagem
        print(f"Constituição: {self.constituicao}")
        print(f"Psique: {self.psique}")
        print(f"Mente: {self.mente}")
        print(f"Destino: {self.destino}")
        print(f"Espírito: {self.espirito}")

    def realizar_evento(self):
        # realiza um evento com o personagem
        evento = random.choices(["Infernais", "Muito Ruins", "Ruins", "Neutros", "Bons", "Muito Bons", "Paradisíacos"],
                                weights=[10, 25, 40, 50, 60, 75, 90], k=1)[0]

        if evento == "Neutros":
            print("Evento neutro.")
            # escolher um evento neutro aleatório

        elif evento in ["Infernais", "Muito Ruins", "Ruins"]:
            print(f"Evento {evento}.")
            intensidade = random.choices(["Infernal", "Muito Ruim", "Ruim"], weights=[15, 35, 50], k=1)[0]
            # escolher um evento negativo aleatório de acordo com a intensidade

        elif evento in ["Bons", "Muito Bons", "Paradisíacos"]:
            print(f"Evento {evento}.")
            intensidade = random.choices(["Paradisíaco", "Muito Bom", "Bom"], weights=[15, 35, 50], k=1)[0]
            # escolher um evento positivo aleatório de acordo com a intensidade

# Definição dos atributos iniciais do personagem
constituicao = 100
psique = 100
mente = 100
destino = 100
espirito = 100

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

# Loop principal do jogo
while True:
    # Incrementa o ano e verifica se um evento vai ocorrer
    ano = ano + 1
    if random.random() < 0.65:
        # "Rola" o dado para determinar a categoria do evento
        evento_categoria = random.choices(["Neutro", "Ruim", "
