import sqlite3
from usuario import usuario

db = sqlite3.connect("finhub.db")
cursor = db.cursor()

# cursor.execute("CREATE TABLE usuarios ("
#                "id INTEGER PRIMARY KEY, "
#                "nome varchar(250) NOT NULL, "
#                "data_nasc date NOT NULL,"
#                "cpf int(11) NOT NULL UNIQUE,"
#                "cep int(8),"
#                "endereco varchar(300),"
#                "agencia int NOT NULL,"
#                "conta int NOT NULL,"
#                "saldo float NOT NULL,"
#                "extrato text,"
#                "status_ativa int(1) NOT NULL
#                )")

# cursor.execute("DROP TABLE cartoes")
#
# cursor.execute("CREATE TABLE cartoes ("
#                "id INTEGER PRIMARY KEY, "
#                "numero int(16) NOT NULL UNIQUE, "
#                "codigo_seguranca int(3) NOT NULL, "
#                "data_validade date NOT NULL, "
#                "debito_credito int(1) NOT NULL"
#                ")")

usuario.Usuario
