from datetime import datetime
import numpy as np
import mysql.connector

# ********** LÓGICA **********
class Usuario:
    def __init__(self, nome, data_nasc, cpf, cep, endereco, agencia="0001", conta=0, saldo=0, *kwargs):
        self.nome = str(nome)
        self.data_nasc = data_nasc
        self.cpf = int(cpf)
        self.cep = int(cep)
        self.endereco = str(endereco)
        self.agencia = int(agencia)
        self.conta = int(self.gerar_numero_conta())
        self.saldo = float(saldo)
        self.extrato = []
        self.status_ativa = "1"

    def criar_conta(self):
        pass  # Enviar as infos para o banco de dados

    def gerar_numero_conta(self):
        # todo: Criar uma condição que verifica no bando de dados se o número já existe. Se sim, gerar novamente.
        return ''.join(map(str, np.random.randint(low=0, high=9, size=6)))

    def formatar_data(self, data_nasc_str):
        data_nasc_datetime = datetime.strptime(data_nasc_str, "%d-%m-%Y")
        return data_nasc_datetime.date().strftime("%d-%m-%Y")

    def depositar(self, valor):
        self.saldo += float(valor)
        transacao = "depósito"
        data_hora_deposito = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        descricao_deposito = f"DEPÓSITO R${valor:.2f}"
        self.adicionar_transacao(transacao, data_hora_deposito, descricao_deposito)

    def sacar(self, valor):
        if valor > self.saldo:
            print(f"R${valor} é maior do que saldo atual. Tente um valor menor.")
        else:
            self.saldo -= float(valor)
            transacao = "saque"
            data_hora_saque = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            descricao_saque = f"SAQUE -R${valor:.2f}"
            self.adicionar_transacao(transacao, data_hora_saque, descricao_saque)

    def transferir(self, valor, beneficiario):
        if valor > self.saldo:
            print(f"R${valor} é maior do que o saldo atual. Tente um valor menor.")
        else:
            self.saldo -= float(valor)
            transacao = "transferência"
            data_hora_transf = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
            descricao_transf = f"TRANSFERÊNCIA -R${valor:.2f} FAVORECIDO: {beneficiario.nome} / {beneficiario.conta}"
            self.adicionar_transacao(transacao, data_hora_transf, descricao_transf)

            beneficiario.saldo += float(valor)
            descricao_transf_beneficiario = f"TRANSFERÊNCIA R${valor:.2f} REMETENTE: {self.nome} / {self.conta}"
            beneficiario.adicionar_transacao(transacao, data_hora_transf, descricao_transf_beneficiario)


    def adicionar_transacao(self, transacao, data_hora, descricao):
        transacao = {"transacao": transacao, "data_hora": data_hora, "descricao": descricao, "novo_saldo": self.saldo}
        self.extrato.append(transacao)

    def consultar_extrato(self):
        if self.extrato == []:
            extrato_formatado = f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} - Não foram realizadas operações até o momento.\n" \
                                f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} - Saldo atual: R${self.saldo:.2f}"
        else:
            extrato_formatado = "\n".join([f"{transacao['data_hora']} - {transacao['descricao']}"
                                           f"\n{transacao['data_hora']} - NOVO SALDO R${transacao['novo_saldo']:.2f}"
                                           for transacao in self.extrato])
        return extrato_formatado

    def consultar_saldo(self):
        return f"{datetime.now().strftime('%d/%m/%Y %H:%M:%S')} - Saldo atual: R${self.saldo:.2f}"

    def encerrar_conta(self):
        if self.saldo > 0:
            return "Conta ainda possui saldo. Saque todo o valor antes de encerrar a conta."
        else:
            confirma = input("Os dados da conta continuarão no banco de dados e o status será mudado para 'inativa'.\n"
                             "Confirma encerramento da conta? [S/N]")
            while confirma not in ['S', 's', 'N', 'n']:
                print("Digite 'S' para 'sim' ou 'N' para 'não'.")
                confirma = input(
                    "Os dados da conta continuarão no banco de dados e o status será mudado para 'inativa'.\n"
                    "Confirma encerramento da conta? [S/N]")
            if confirma in ['S', 's']:
                self.status_ativa = "0"
                print('Status atual da conta: inativa')
            elif confirma in ['N', 'n']:
                print('Status atual da conta: ativa')

# ********** BANCO DE DADOS **********
bancodedados = mysql.connector.connect(
    host="localhost",
    user="root",
    database="finhub"
)

cursor = bancodedados.cursor()

# CRIANDO O BANCO DE DADOS
# cursor.execute("CREATE DATABASE finhub")

# CRIANDO A TABELA USUÁRIOS
# cursor.execute("CREATE TABLE usuarios ("
#                "id INT AUTO_INCREMENT PRIMARY KEY, "
#                "nome VARCHAR(255) NOT NULL,"
#                "data_nasc DATE,"
#                "cpf INT(11) NOT NULL UNIQUE,"
#                "cep INT(8),"
#                "endereco VARCHAR(255),"
#                "agencia INT(4) NOT NULL,"
#                "conta INT(6) NOT NULL UNIQUE,"
#                "saldo FLOAT NOT NULL,"
#                "status_ativa BOOL"
#                ")")

# INSERINDO OS DADOS NA TABELA

usuario_1 = Usuario(
    nome="Regina Soares",
    data_nasc="04-02-1970",
    cpf=12345132112,
    cep=2131901,
    endereco="Rua Radialista Waldomiro Constant 79",
    conta=321123,
    saldo=11
    )

# Retire dos comentários para inserir os dados
comando = "INSERT INTO usuarios (nome, data_nasc, cpf, cep, endereco, agencia, conta, saldo, status_ativa)" \
          "VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"
vals = (
    usuario_1.nome,
    usuario_1.data_nasc,
    usuario_1.cpf,
    usuario_1.cep,
    usuario_1.endereco,
    usuario_1.agencia,
    usuario_1.conta,
    usuario_1.saldo,
    usuario_1.status_ativa
    )


bancodedados.commit()


# ********** TESTANDO AS FUNCIONALIDADES **********
# usuario_1 = Usuario(
#     nome="Regina Soares",
#     data_nasc="04/02/1970",
#     cpf=12345132112,
#     cep=2131901,
#     endereco="Rua Radialista Waldomiro Constant 79",
#     conta=321123,
#     saldo=11
#     )
#
# usuario_2 = Usuario(
#     nome="Álvaro Duarte",
#     data_nasc="10/07/1984",
#     cpf=112233,
#     cep=12345600,
#     endereco="Rua Vinte e Um 425",
#     conta=321155
#     )

# print(usuario_1.conta)
# print(bancodedados)
