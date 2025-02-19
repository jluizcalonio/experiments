from datetime import datetime
import numpy as np
import mysql.connector

class Cartao:
    def __init__(self, nome_titular):
        self.nome_titular = nome_titular
        self.numero = int(self.gerar_numero())
        self.codigo_seguranca = int(self.gerar_codigo_seguranca())
        self.data_validade = self.definir_data_validade(datetime.now().year)
        self.debito_credito = True  # True se for débito e crédito, False se for apenas débito
        self.bancodedados = mysql.connector.connect(
            host="localhost",
            user="root",
            database="finhub"
        )
        self.cursor = self.bancodedados.cursor()


    def gerar_numero(self):
        # todo: Criar uma condição que verifica no banco de dados se o número já existe. Se sim, gerar novamente.
        self.cursor.execute("SELECT conta FROM usuarios")
        usuarios_contas = self.cursor.fetchall()
        # while numero_conta
        numero_conta = ''.join(map(str, np.random.randint(low=0, high=9, size=16)))
        return ''.join(map(str, np.random.randint(low=0, high=9, size=16)))

    def gerar_codigo_seguranca(self):
        return ''.join(map(str, np.random.randint(low=0, high=9, size=3)))

    # # Verificar no banco de dados se número já está sendo utilizado
    # def validar_numero_cartao(self, numero):
    #     pass
    #
    # # Verificar no banco de dados se código já está sendo utilizado
    # def validar_codigo_seguranca(self, codigo_seguranca):
    #     pass

    def definir_data_validade(self, ano_atual):
        mes_atual = datetime.now().month
        data_validade = datetime.strptime(f"{str(mes_atual)}/{str(ano_atual + 10)}", "%m/%Y")
        data_validade = data_validade.date().strftime("%m/%Y")
        return data_validade

# cartao_teste = Cartao("João Luiz Leal")
# print(cartao_teste.data_validade)
# print(cartao_teste.numero)
# print(cartao_teste.codigo_seguranca)
# print(type(cartao_teste.codigo_seguranca))
# print(cartao_teste.nome_titular)

bancodedados = mysql.connector.connect(
    host="localhost",
    user="root",
    database="finhub"
)

cursor = bancodedados.cursor()

cursor.execute("CREATE TABLE cartoes ("
               "id INT AUTO_INCREMENT PRIMARY KEY,"
               "codigo_seguranca INT(3) NOT NULL,"
               "debito_credito BOOL"
               ")")

cursor.execute("ALTER TABLE cartoes ("
               "ADD FOREIGN KEY (nome_titular)"
               "REFERENCES usuarios)")

# todo: criar tabela para os cartões
# todo: Criar uma condição que verifica no banco de dados se o número já existe. Se sim, gerar novamente.
cursor.execute("SELECT nome_titular, numero FROM cartoes")
cartoes_numeros = cursor.fetchall()
print(cartoes_numeros)
numero_teste = ''.join(map(str, np.random.randint(low=0, high=9, size=16)))
print(numero_teste)
if numero_teste in cartoes_numeros:
    print(f"{numero_teste} já está presente no banco de dados!")
else:
    print(f"{numero_teste} pode ser utilizado!")
# for x in usuarios_contas:
#     contas.append(x)
