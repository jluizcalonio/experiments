import time
import psutil
import datetime

arquivo = "tempo_jogado.txt"
tempo_inicial = time.time()

while True:
    # Verifica se o jogo está em execução
    jogo_em_execucao = False
    for processo in psutil.process_iter(["name"]):
        if processo.info["name"] == "intravenous.exe":
            jogo_em_execucao = True
            break

    if jogo_em_execucao:
        with open(arquivo, "a") as f:
            data = datetime.datetime.now().strftime("%Y-%m-%d")
            tempo_jogado = time.time() - tempo_inicial
            f.write(f"{data} - {tempo_jogado}\n")
    else:
        break

    time.sleep(1)
