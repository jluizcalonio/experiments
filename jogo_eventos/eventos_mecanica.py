import random
import eventos

class Eventos_mecanica:

    def __init__(self):
        self.categorias = eventos.Evento().categorias

    def escolher_evento(self, evento):
        probabilidades = [5, 15, 35, 35, 35, 15, 5]
        categoria = random.choices(self.categorias, weights=probabilidades, k=1)
        self.ativar_evento(categoria, )

    def ativar_evento(self, categoria_evento_escolhido, evento_escolhido):
        self.texto = eventos.Evento().categorias_eventos_textos[categoria_evento_escolhido]
        # Aplicar as devidas mudanças na pontuação.
