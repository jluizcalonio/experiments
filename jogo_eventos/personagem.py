class Personagem:
    def __init__(self):
        self.nome = ""
        self.sexo = ""
        self.constituicao = 100
        self.psique = 100
        self.mente = 100
        self.destino = 100
        self.espirito = 100

        self.personagem_normal = True
        self.personagem_morto = False
        self.personagem_louco = False
        self.personagem_vegetativo = False
        self.personagem_escravizado = False
        self.personagem_azarado = False

    def definir_nome_sexo(self):
        nome_escolhido = input("Qual o nome do personagem?")
        self.nome = nome_escolhido
        print(f"Seu personagem se chama {self.nome}")
        sexo_escolhido = input("Qual o sexo do personagem [homem/mulher]?")
        self.sexo = sexo_escolhido
        print(f"Seu personagem é {self.sexo}")

    def reduzir_constituicao(self, valor):
        self.constituicao -= valor

    def reduzir_psique(self, valor):
        self.psique -= valor

    def reduzir_mente(self, valor):
        self.mente -= valor

    def reduzir_destino(self, valor):
        self.destino -= valor

    def reduzir_espirito(self, valor):
        self.espirito -= valor

    def verificar_estado(self):
        # verifica se o personagem ainda está vivo e se não está em estado vegetativo ou loucura ou outro estado.
        if self.constituicao <= 0:
            print(f"{self.nome} morreu.")
            self.personagem_normal = False
            self.personagem_morto = True
            # Game over

        elif self.psique <= 0:
            print(f"{self.nome} ficou louco.")
            self.personagem_normal = False
            self.personagem_louco = True
            # Perde controle, usuário interage de forma muito limitada com o char

        elif self.mente <= 0:
            print(f"{self.nome} entrou em estado vegetativo.")
            self.personagem_normal = False
            self.personagem_vegetativo = True
            # Perde o controle totalmente e usuário só fica parado enqto a vida passa
            # Vai perdendo stats, mas tem uma pequena chance de ele voltar a vida com poucos pontos de mente

        elif self.espirito <= 0:
            print(f"{self.nome} foi escravizado.")
            self.personagem_normal = False
            self.personagem_escravizado = True
            # Similar loucura, mas as atitudes dependem do ser que possui o personagem
            # Jogador interage de forma muito limitada

        elif self.destino <= 0:
            print(f"{self.nome} está assolado(a) pela má sorte. Cuidado!")
            self.personagem_normal = False
            self.personagem_azarado = True
            # Chances MUITO grandes de cada interação/evento dar errado.

    def mostrar_atributos(self):
        # mostra os atributos do personagem
        print(f"Constituição: {self.constituicao}")
        print(f"Psique: {self.psique}")
        print(f"Mente: {self.mente}")
        print(f"Destino: {self.destino}")
        print(f"Espírito: {self.espirito}")