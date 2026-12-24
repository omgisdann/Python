import sqlite3

class Usuario:
    # A pessoa vai cadastrar um usuário para acessar o aplicativo, sendo necessario passar SÓ o nome e o email.
    def __init__(self, nome, email):
        self._nome = nome
        self._email = email

        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                email TEXT
            )
            """)

        cursor.execute("""
            INSERT INTO usuarios(nome, email)
            VALUES(?,?)
        """, (self._nome, self._email))

        conexao.commit()
        conexao.close()

    
    @property
    def nome(self):
        return self._nome

    @property
    def email(self):
        return self._email

    @nome.setter
    def nome(self, novo_nome):
        self._nome = novo_nome

    @email.setter
    def email(self, novo_email):
        self._email = novo_email
    

class Movimentacoes:
    #Guarda as movimentações (Seja ela uma receita ou despesa)
    def __init__(self, tipo_movimentacao):
        tipo_movimentacao = tipo_movimentacao.lower()
        self.pergunta_inicial = tipo_movimentacao
        if self.pergunta_inicial == 'receita':
            receita = int(input("Informe uma receita "))
            fonte =   input("Origem da receita: ")
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tipo (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    receita INT,
                    fonte TEXT,
                    tipo TEXT,
                    despesa INT
                )
                """)
            cursor.execute("""
                INSERT INTO tipo (receita, fonte, tipo, despesa)
                VALUES(?,?,?,?)
            """, (receita, fonte, "Receita", 0))
            conexao.commit()
            conexao.close()
        else:
            despesa = int(input("Informe uma despesa "))
            fonte =   input("Origem da despesa: ")
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tipo (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    receita INT,
                    fonte TEXT,
                    tipo TEXT,
                    despesa INT
                )
                """)
            cursor.execute("""
                INSERT INTO tipo (receita, fonte, tipo, despesa)
                VALUES(?,?,?,?)
            """, (0, fonte, "Despesa", despesa))
            conexao.commit()
            conexao.close()


class Exclusao:
    def __init__(self, id_movimentacao):
        self.id_movimentacao = id_movimentacao
        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        DELETE
        FROM tipo
        WHERE id = ?
        """, [self.id_movimentacao])
        conexao.commit()

