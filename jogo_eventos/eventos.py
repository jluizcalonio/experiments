# Listas de eventos para cada categoria e intensidade
class Evento:
    def __init__(self):
        self.categorias = ["infernais", "muito ruins", "ruins", "neutros", "bons", "muito bons", "paradisíacos"]

        self.categorias_eventos_textos = {
            "neutros": [
                "Nada de especial aconteceu este ano.",
                "Você encontrou uma moeda na rua.",
                "Você teve um dia agradável no parque."
            ],

            "ruins": [
                "Você ficou doente e sua constituição foi reduzida em 20 pontos.",
                         "Você sofreu um acidente e perdeu 30 pontos de constituição.",
                         "Um parente próximo faleceu, afetando sua psique e mente em -10 pontos cada."
            ],

            "muito_ruins": [
                "Você foi vítima de um assalto e perdeu 50 pontos de constituição.",
                "Você foi demitido do emprego e sua psique foi afetada em -20 pontos.",
                "Sua casa foi destruída em um incêndio, afetando sua mente e psique em -30 pontos cada."

            ],

            "infernais": [
                "Você foi possuído por um demônio e perdeu 80 pontos de constituição e 50 pontos de psique.",
                "Você cometeu um assassinato e agora vive em constante medo e paranoia, afetando sua psique e mente em -70 pontos cada.",
                "Você assinou um contrato com um demônio, ganhando poderes sobrenaturais mas tendo que pagar um preço terrível. Seu destino e espírito foram afetados em -50 pontos cada."
            ],
            "bons": [
                "Você conseguiu um novo emprego, melhorando sua situação financeira e aumentando sua psique em 20 pontos.",
                "Você se apaixonou e encontrou a felicidade, aumentando sua psique e mente em 30 pontos cada.",
                "Você ganhou um prêmio por um trabalho bem feito, aumentando sua autoestima e sua psique em 40 pontos."
            ],

            "muito bons": [
                "Você ganhou na loteria e agora é rico, aumentando sua situação financeira e seu destino em 50 pontos cada.",
                "Você salvou a vida de alguém e agora é considerado um herói, aumentando sua autoestima e seu espírito em 70 pontos cada.",
                "Você teve um encontro com uma entidade divina que lhe deu um presente divino, aumentando seu espírito em 80 pontos."

            ],

            "paradisíacos": [
                "Você foi levado ao paraíso e teve um vislumbre da verdadeira felicidade, aumentando todos os seus atributos em 100 pontos.",
                "Você fez um pacto com um anjo e agora tem sua proteção, aumentando seu destino e espírito em 100 pontos cada.",
                "Você se tornou um ser divino, transcendendo sua condição humana e aumentando todos os seus atributos em 150 pontos."
            ],
        }
