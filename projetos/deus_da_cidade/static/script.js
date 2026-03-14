const mapGrid = document.getElementById("mapGrid");
const districtSelect = document.getElementById("districtSelect");
const actionType = document.getElementById("actionType");
const intensity = document.getElementById("intensity");
const intensityValue = document.getElementById("intensityValue");
const overview = document.getElementById("overview");
const requests = document.getElementById("requests");
const logList = document.getElementById("logList");
const grimorioList = document.getElementById("grimorioList");
const castActionBtn = document.getElementById("castActionBtn");
const newGameBtn = document.getElementById("newGameBtn");

let gameState = null;

intensity.addEventListener("input", () => {
  intensityValue.textContent = intensity.value;
});

newGameBtn.addEventListener("click", async () => {
  const name = document.getElementById("godName").value || "Sua Divindade";
  const sphere = document.getElementById("sphereSelect").value;
  const state = await postJson("/api/new_game", { name, sphere });
  render(state);
});

castActionBtn.addEventListener("click", async () => {
  if (!gameState) return;
  const district_name = districtSelect.value;
  const state = await postJson("/api/action", {
    district_name,
    action_type: actionType.value,
    intensity: Number(intensity.value),
  });
  render(state);
});

function topDominant(fervor) {
  return Object.entries(fervor).sort((a, b) => b[1] - a[1])[0];
}

function render(state) {
  gameState = state;

  districtSelect.innerHTML = "";
  mapGrid.innerHTML = "";

  state.mapa.forEach((district) => {
    const [dominantName, dominantValue] = topDominant(district.fervor);

    const card = document.createElement("div");
    card.className = `district ${dominantName === state.player_name ? "player" : "rival"}`;
    card.innerHTML = `
      <strong>${district.nome}</strong>
      <div class="dominio">Domínio: ${dominantName} (${dominantValue})</div>
      <div>Riqueza: ${district.riqueza} | Estabilidade: ${district.estabilidade}</div>
      <div class="crise">Crises: ${district.crises.length ? district.crises.join(", ") : "sem crises"}</div>
    `;

    mapGrid.appendChild(card);

    const option = document.createElement("option");
    option.value = district.nome;
    option.textContent = district.nome;
    districtSelect.appendChild(option);
  });

  const player = state.gods.find((g) => g.nome === state.player_name);
  overview.innerHTML = `
    <h3>Painel Divino</h3>
    <p><strong>Turno:</strong> ${state.turno}</p>
    <p><strong>Esfera:</strong> ${state.player_sphere}</p>
    <p><strong>Favor divino:</strong> ${player.favor_divino}</p>
    <p><strong>Seguidores:</strong> ${player.seguidores}</p>
  `;

  requests.innerHTML = `
    <h3>Pedidos dos Seguidores</h3>
    <ul>${state.pedidos.map((p) => `<li>${p}</li>`).join("")}</ul>
  `;

  logList.innerHTML = state.log.slice().reverse().map((line) => `<li>${line}</li>`).join("");

  const spells = state.grimorio[state.player_sphere] || [];
  grimorioList.innerHTML = spells.map((s) => `<li>${s}</li>`).join("");
}

async function postJson(url, payload) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return response.json();
}

async function init() {
  const response = await fetch("/api/state");
  const state = await response.json();
  render(state);
}

init();
