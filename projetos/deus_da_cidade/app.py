from __future__ import annotations

import random
from dataclasses import dataclass, field, asdict
from typing import Dict, List

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)

SPHERES = {
    "Amor": {
        "foco": ["aliança", "fertilidade", "cura", "beleza"],
        "seguidores": ["casais", "artistas", "curandeiros", "diplomatas"],
    },
    "Destruição": {
        "foco": ["fogo", "guerra", "medo", "ruína"],
        "seguidores": ["saqueadores", "fanáticos", "mercenários", "vingadores"],
    },
    "Conhecimento": {
        "foco": ["escrita", "astros", "segredos", "memória"],
        "seguidores": ["eruditos", "escribas", "astrônomos", "alquimistas"],
    },
    "Natureza": {
        "foco": ["estações", "colheita", "bestas", "rios"],
        "seguidores": ["caçadores", "druidas", "pastores", "herbalistas"],
    },
    "Comércio": {
        "foco": ["rotas", "moeda", "juramentos", "portos"],
        "seguidores": ["mercadores", "banqueiros", "caravaneiros", "artífices"],
    },
}

ACTION_TYPES = ["inspiracao", "visao", "voz", "milagre"]
CULT_REQUESTS = [
    "proteger bairros vulneráveis",
    "curar uma praga silenciosa",
    "guiar uma expedição ao subterrâneo",
    "garantir boa colheita no próximo ciclo",
    "revelar um traidor interno",
    "abençoar um ritual de passagem",
]

RITUAL_PURPOSES = [
    "cura", "espionagem", "conversão", "sabotagem", "prosperidade", "defesa",
    "invocação", "purificação", "aprisionamento", "metamorfose", "navegação",
    "resiliência", "agitação social", "legitimação política", "domínio territorial",
]


@dataclass
class District:
    x: int
    y: int
    nome: str
    riqueza: int
    estabilidade: int
    fervor: Dict[str, int] = field(default_factory=dict)
    crises: List[str] = field(default_factory=list)


@dataclass
class God:
    nome: str
    esfera: str
    favor_divino: int
    seguidores: int
    estilo: str


@dataclass
class SimulationState:
    turno: int = 1
    player_name: str = "Sua Divindade"
    player_sphere: str = "Conhecimento"
    gods: List[God] = field(default_factory=list)
    mapa: List[District] = field(default_factory=list)
    log: List[str] = field(default_factory=list)
    pedidos: List[str] = field(default_factory=list)
    grimorio: Dict[str, List[str]] = field(default_factory=dict)

    def to_dict(self) -> dict:
        return {
            "turno": self.turno,
            "player_name": self.player_name,
            "player_sphere": self.player_sphere,
            "gods": [asdict(g) for g in self.gods],
            "mapa": [asdict(d) for d in self.mapa],
            "log": self.log[-12:],
            "pedidos": self.pedidos,
            "grimorio": self.grimorio,
        }


STATE = SimulationState()


def generate_grimoire() -> Dict[str, List[str]]:
    grimoire: Dict[str, List[str]] = {}
    for sphere, info in SPHERES.items():
        spells = []
        for focus in info["foco"]:
            for purpose in RITUAL_PURPOSES:
                spells.append(f"Rito de {focus.title()} para {purpose}")
        random.shuffle(spells)
        grimoire[sphere] = spells[:30]
    return grimoire


def bootstrap_state(player_name: str = "Sua Divindade", player_sphere: str = "Conhecimento") -> None:
    random.seed()
    STATE.turno = 1
    STATE.player_name = player_name
    STATE.player_sphere = player_sphere if player_sphere in SPHERES else "Conhecimento"

    enemy_spheres = [s for s in SPHERES.keys() if s != STATE.player_sphere]
    random.shuffle(enemy_spheres)
    STATE.gods = [
        God(STATE.player_name, STATE.player_sphere, 55, 320, "Adaptativo"),
        God("Azhkar", enemy_spheres[0], 48, 260, "Agressivo"),
        God("Lysenne", enemy_spheres[1], 50, 280, "Intrigante"),
        God("Orvath", enemy_spheres[2], 46, 240, "Expansionista"),
    ]

    district_names = [
        "Porto Antigo", "Colinas de Bronze", "Bairro das Lanternas", "Templo Velado",
        "Mercado das Pontes", "Jardins Suspensos", "Fornalha Baixa", "Canal Norte",
        "Praça dos Juramentos", "Muralha Leste", "Cisternas", "Rua dos Astrólogos",
    ]

    STATE.mapa = []
    idx = 0
    for y in range(3):
        for x in range(4):
            fervor = {god.nome: random.randint(5, 40) for god in STATE.gods}
            STATE.mapa.append(
                District(
                    x=x,
                    y=y,
                    nome=district_names[idx],
                    riqueza=random.randint(30, 85),
                    estabilidade=random.randint(35, 80),
                    fervor=fervor,
                    crises=random.sample(
                        ["fome", "culto rival", "praga", "crime", "seca", "heresia"],
                        k=random.randint(0, 2),
                    ),
                )
            )
            idx += 1

    STATE.log = [
        "Você desperta na cidade e sente milhares de orações fragmentadas.",
        "Os deuses rivais já disputam influência em múltiplos bairros.",
    ]
    STATE.pedidos = random.sample(CULT_REQUESTS, k=3)
    STATE.grimorio = generate_grimoire()


def resolve_action(god_name: str, district_name: str, action_type: str, intensity: int) -> str:
    god = next(g for g in STATE.gods if g.nome == god_name)
    district = next(d for d in STATE.mapa if d.nome == district_name)

    base_power = intensity + random.randint(-6, 8)
    clarity_penalty = random.randint(0, 20)
    effective = max(1, base_power - clarity_penalty // 2)

    if action_type == "inspiracao":
        delta = effective // 3
        district.riqueza = min(100, district.riqueza + delta)
        district.estabilidade = min(100, district.estabilidade + delta // 2)
    elif action_type == "visao":
        delta = effective // 2
        if district.crises and delta > 10:
            district.crises.pop(0)
        district.estabilidade = min(100, district.estabilidade + delta // 2)
    elif action_type == "voz":
        delta = effective // 2
        district.estabilidade = max(0, district.estabilidade - (8 if delta < 8 else 2))
    else:  # milagre
        delta = effective
        district.estabilidade = min(100, district.estabilidade + delta // 4)

    district.fervor[god.nome] = min(100, district.fervor[god.nome] + effective)

    for rival in STATE.gods:
        if rival.nome != god.nome:
            district.fervor[rival.nome] = max(0, district.fervor[rival.nome] - random.randint(1, 5))

    god.favor_divino = max(0, min(100, god.favor_divino + random.randint(-3, 5)))
    god.seguidores = max(80, god.seguidores + random.randint(-12, 24) + effective // 2)

    ambiguity = [
        "A mensagem chegou truncada e metade do culto interpretou de forma literal.",
        "A visão foi vista como metáfora e gerou facções internas.",
        "O presságio fortaleceu a fé, mas criou rumores imprevisíveis.",
        "A intervenção foi aceita como milagre inequívoco.",
    ]

    return (
        f"{god.nome} usou {action_type} em {district.nome}."
        f" Poder efetivo: {effective}. {random.choice(ambiguity)}"
    )


def run_world_tick() -> None:
    for district in STATE.mapa:
        dominant = max(district.fervor, key=district.fervor.get)
        district.riqueza = max(0, min(100, district.riqueza + random.randint(-4, 5)))
        district.estabilidade = max(0, min(100, district.estabilidade + random.randint(-5, 4)))

        if district.estabilidade < 25 and random.random() < 0.35:
            district.crises.append(random.choice(["motim", "incêndio", "seita apocalíptica", "êxodo"]))
            district.crises = district.crises[:3]

        if dominant != STATE.player_name and random.random() < 0.4:
            district.fervor[STATE.player_name] = max(0, district.fervor[STATE.player_name] - random.randint(1, 6))

    for rival in STATE.gods[1:]:
        target = random.choice(STATE.mapa)
        move = resolve_action(rival.nome, target.nome, random.choice(ACTION_TYPES), random.randint(7, 18))
        STATE.log.append(f"[Rival] {move}")

    STATE.pedidos = random.sample(CULT_REQUESTS, k=3)
    STATE.turno += 1


@app.route("/")
def index():
    return render_template("index.html", spheres=list(SPHERES.keys()), actions=ACTION_TYPES)


@app.route("/api/new_game", methods=["POST"])
def new_game():
    payload = request.get_json(force=True)
    bootstrap_state(payload.get("name", "Sua Divindade"), payload.get("sphere", "Conhecimento"))
    return jsonify(STATE.to_dict())


@app.route("/api/state")
def get_state():
    if not STATE.gods:
        bootstrap_state()
    return jsonify(STATE.to_dict())


@app.route("/api/action", methods=["POST"])
def do_action():
    payload = request.get_json(force=True)
    log_line = resolve_action(
        STATE.player_name,
        payload["district_name"],
        payload["action_type"],
        int(payload.get("intensity", 10)),
    )
    STATE.log.append(f"[Você] {log_line}")

    run_world_tick()

    districts_player_dominates = [
        d for d in STATE.mapa if max(d.fervor, key=d.fervor.get) == STATE.player_name
    ]
    if len(districts_player_dominates) == len(STATE.mapa):
        STATE.log.append("Seu culto tornou-se o único poder religioso da cidade. Vitória teológica!")

    return jsonify(STATE.to_dict())


if __name__ == "__main__":
    bootstrap_state()
    app.run(debug=True, host="0.0.0.0", port=5000)
