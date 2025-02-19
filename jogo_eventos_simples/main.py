import random

class Personagem:
    def __init__(self):
        self.nome = "Anônimo"
        self.saude = 100
        self.energia = 100
        self.humor = 100
        self.probabilidade_evento_positivo = 0.5
        self.probabilidade_evento_negativo = 0.5
        self.caracteristicas = {
            'serenidade': random.uniform(0, 1),
            'racionalidade': random.uniform(0, 1),
            'otimismo': random.uniform(0, 1),
            # Adicione mais características conforme necessário
        }

    def nomear_personagem(self):
        self.nome = input("Nomeie seu personagem: ")
        if self.nome.strip() == "":
            self.nome = "Anônimo"

    def obter_titulo(self):
        serenidade = self.caracteristicas['serenidade']
        racionalidade = self.caracteristicas['racionalidade']
        otimismo = self.caracteristicas['otimismo']

        # Lógica para atribuir títulos com base nas faixas de valores das características
        if serenidade >= 0.9 and racionalidade >= 0.9 and otimismo >= 0.9:
            return "O Herói"
        elif serenidade >= 0.8 and racionalidade >= 0.8 and otimismo >= 0.8:
            return "O Sábio"
        elif serenidade >= 0.6 and racionalidade >= 0.6 and otimismo >= 0.6:
            return "O Capaz"
        elif serenidade <= 0.2 and racionalidade <= 0.2 and otimismo <= 0.2:
            return "O Comum"
        elif serenidade <= 0.1 and racionalidade <= 0.1 and otimismo <= 0.1:
            return "O Bastardo"
        elif serenidade <= 0 and racionalidade <= 0 and otimismo <= 0:
            return "O Atrofiado"
        elif serenidade >= 0.8 and racionalidade < 0.8 and otimismo < 0.8:
            return "O Sereno"
        elif racionalidade >= 0.8 and serenidade < 0.8 and otimismo < 0.8:
            return "O Racional"
        elif otimismo >= 0.8 and serenidade < 0.8 and racionalidade < 0.8:
            return "O Otimista"
        elif serenidade >= 0.8 and racionalidade >= 0.8:
            return "O Filósofo Calmo"
        elif serenidade >= 0.8 and otimismo >= 0.8:
            return "O Portador da Esperança"
        elif racionalidade >= 0.8 and otimismo >= 0.8:
            return "O Visionário Realista"
        else:
            return "O Desconhecido"

    def exibir_status(self):
        print(f"Saúde: {self.saude} | Energia: {self.energia} | Humor: {self.humor}")

    def exibir_caracteristicas(self):
        print(f"Serenidade: {self.caracteristicas['serenidade']:.2f} | Racionalidade: {self.caracteristicas['racionalidade']:.2f} | Otimismo: {self.caracteristicas['otimismo']:.2f}")

    def evento_positivo(self):
        eventos = [
            {"descricao": f"{self.nome} encontrou uma pequena fortuna perdida no chão e se sentiu sortudo!",
             "saude": 10, "energia": 10, "humor": 15},
            {"descricao": f"Um amigo surpresa apareceu para passar o dia com {self.nome}, animando seu dia!",
             "saude": 15, "energia": 10, "humor": 10},
            {"descricao": f"{self.nome} ganhou ingressos para um show que estava ansioso para assistir, tornando-o muito feliz!",
              "saude": 5, "energia": 5, "humor": 20},
            {"descricao": f"{self.nome} recebeu um elogio no trabalho, aumentando sua autoestima!",
             "saude": 5, "energia": 5, "humor": 10},
            # Adicione mais eventos positivos conforme desejado
        ]
        evento = random.choice(eventos)
        self.saude += evento['saude']
        self.energia += evento['energia']
        self.humor += evento['humor']

        print(evento['descricao'])
        # Exibir informações sobre os ganhos do personagem
        print(
            f"+{self.saude - 100} de saúde, +{self.energia - 100} de energia e +{self.humor - 100} de humor.")
        self.exibir_status()

    def evento_negativo(self):
        eventos = [
            {"descricao": f"{self.nome} perdeu o ônibus para o trabalho e chegou atrasado, se sentindo frustrado.",
             "saude": 10, "energia": 10, "humor": 15},
            {"descricao": f"{self.nome} teve uma discussão com um colega, deixando-o chateado e irritado.",
             "saude": 15, "energia": 10, "humor": 10},
            {"descricao": f"{self.nome} esqueceu de pagar uma conta importante, causando preocupação.",
             "saude": 5, "energia": 5, "humor": 10},
            {"descricao": f"{self.nome} recebeu uma notícia desagradável, deixando-o triste e abatido.",
             "saude": 5, "energia": 5, "humor": 15},
            # Adicione mais eventos negativos conforme desejado
        ]
        evento = random.choice(eventos)
        self.saude -= evento['saude']
        self.energia -= evento['energia']
        self.humor -= evento['humor']

        print(evento['descricao'])
        # Exibir informações sobre os ganhos do personagem
        print(
            f"-{100 - self.saude} de saúde, -{100 - self.energia} de energia e -{100 - self.humor} de humor.")
        self.exibir_status()

    def reagir_evento(self):
        chance_evento = random.random()
        if chance_evento < self.probabilidade_evento_positivo:
            self.evento_positivo()
        else:
            self.evento_negativo()

        # Ajustar probabilidades de eventos futuros com base nas características do personagem
        self.probabilidade_evento_positivo += self.caracteristicas['otimismo'] * 0.1
        self.probabilidade_evento_negativo += self.caracteristicas['serenidade'] * 0.1

        # Limitar as probabilidades entre 0 e 1
        self.probabilidade_evento_positivo = max(0, min(1, self.probabilidade_evento_positivo))
        self.probabilidade_evento_negativo = max(0, min(1, self.probabilidade_evento_negativo))

        # Ajustar o impacto dos eventos com base nas características do personagem
        self.saude = max(0, min(100, self.saude + self.caracteristicas['serenidade'] * random.randint(-5, 5)))
        self.energia = max(0, min(100, self.energia + self.caracteristicas['racionalidade'] * random.randint(-5, 5)))
        self.humor = max(0, min(100, self.humor + self.caracteristicas['otimismo'] * random.randint(-5, 5)))

# Exemplo de uso:
personagem = Personagem()
# personagem.nomear_personagem()
print(f"{personagem.nome}, {personagem.obter_titulo()}")
personagem.exibir_caracteristicas()
personagem.exibir_status()

personagem.reagir_evento()
