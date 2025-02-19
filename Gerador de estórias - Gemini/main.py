import random

class Story:
    def __init__(self, setting, character, goal, conflict, resolution):
        self.setting = setting
        self.character = character
        self.goal = goal
        self.conflict = conflict
        self.resolution = resolution
        self.resolution_ending = "feliz para sempre"  # Defina um valor padrão

    def __str__(self):
        return f"""
Em um {self.setting}, havia uma vez um(a) {self.character} chamado(a) {self.character.name}. {self.character.description}

{self.character} tinha o objetivo de {self.goal}.

Mas {self.character} foi confrontado(a) por um(a) {self.conflict}.

{self.character} superou o conflito {self.resolution}.

E assim, {self.character.name} viveu {self.resolution_ending}.
        """


class Character:
    def __init__(self, name, personality, description):
        self.name = name
        self.personality = personality
        self.description = description

    def __str__(self):
        return f"""
Nome: {self.name}
Personalidade: {self.personality}
Descrição: {self.description}
        """


characters = [
    {"name": "Arthur", "personality": "corajoso e aventureiro", "description": "um jovem cavaleiro"},
    {"name": "Elisa", "personality": "destemida e inteligente", "description": "uma princesa guerreira"},
    {"name": "Gandalf", "personality": "sábio e poderoso", "description": "um mago ancião"},
    {"name": "Aragorn", "personality": "fiel e leal", "description": "um rei guerreiro"},
    {"name": "Lyra", "personality": "astuta e astuta", "description": "uma jovem ladra"},
]


def generate_story():
    setting = random.choice(["Em um reino distante", "Em uma floresta encantada", "Em uma ilha misteriosa", "Em um mundo paralelo", "Em um futuro distante"])
    character_data = random.choice(characters)
    character = Character(character_data["name"], character_data["personality"], character_data["description"])
    goal = random.choice(["salvar o reino", "derrotar um dragão", "encontrar o amor verdadeiro", "descobrir um segredo antigo", "proteger o mundo de uma ameaça"])
    conflict = random.choice(["um exército de orcs", "uma bruxa malvada", "um monstro terrível", "um feitiço amaldiçoado", "uma profecia sinistra"])
    resolution = random.choice(["com a ajuda de seus amigos", "usando sua inteligência", "com sua força e coragem", "com a ajuda de um artefato mágico", "com um sacrifício heroico"])

    story = Story(setting, character, goal, conflict, resolution)
    return story


if __name__ == "__main__":
    story = generate_story()
    print(story)
