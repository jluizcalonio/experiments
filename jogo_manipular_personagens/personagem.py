class Personagem:
    # Relacionamentos é uma lista com dicionários,
    # esses dicionários possuem 3 chaves e seus respectivos valores:
    # Primeira chave é o nome da pessoa a quem ele está relacionado
    # Segunda, é a opinião (valor entre -100 e 100)
    # Terceira é o status de relacionamento.
    # Além disso, há também

    # Profissão vai tirar de uma lista
    def __init__(self, nome, idade, profissao, riqueza, saude, relacionamentos):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao
        self.riqueza = riqueza
        self.saude = saude
        self.relacionamentos = {"nome": "null", "opiniao": 0, "status": "indiferente"}

    def enriquecer(self, valor):
        self.riqueza += valor

    def matar(self):
        self.saude = 0

    def apaixonar(self, outro_personagem):
        self.relacionamentos[outro_personagem] = "paixao"
# Relacionamentos tem que ser uma lista de dicionários.
# Sendo que, cada chave é um personagem, cada valor é o status de relacionamento
    # Ex: "João": "namoro", "Silvio": "rivalidade"
# Podemos definir então alguns status: namoro, rivalidade, casamento, indiferente

    def causar_doenca(self, doenca):
        self.saude -= doenca.dano

    def causar_amizade(self, outro_personagem):
        self.relacionamentos[outro_personagem] = "amizade"

    def causar_inimizade(self, outro_personagem):
        self.relacionamentos[outro_personagem] = "rivalidade"

    def causar_briga(self, outros_personagens):
        for outro_personagem in outros_personagens:
            self.relacionamentos[outro_personagem] = "rivalidade"
            outro_personagem.relacionamentos[self] = "rivalidade"

    def aumentar_opiniao(self, outro_personagem, valor):
        self.relacionamentos[outro_personagem]["opiniao"] += valor

    def diminuir_opiniao(self, outro_personagem, valor):
        self.relacionamentos[outro_personagem]["opiniao"] -= valor
