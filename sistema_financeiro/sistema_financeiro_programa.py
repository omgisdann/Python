import sqlite3

class Usuario:
    # A pessoa vai cadastrar um usuário para acessar o aplicativo, sendo necessario passar SÓ o nome e o email.
    def __init__(self, nome, email):
        nome = nome
        email = email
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
        """, [self._nome, self._email])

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
            """, [receita, fonte, "receita", 0])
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
            """, [0, fonte, "despesa", despesa])
            conexao.commit()
            conexao.close()


class Modificacao:
    def __init__(self, tipo_modificacao):
        tipo_modificacao = tipo_modificacao.lower()
        self.tipo_modificacao = tipo_modificacao
        if 'excluir' in self.tipo_modificacao or 'deletar' in self.tipo_modificacao or 'apagar' in self.tipo_modificacao:
            id_movimentacao = int(input("Digite o ID da movimentação a ser excluida! "))
            self.id_movimentacao = id_movimentacao
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
            DELETE
            FROM tipo
            WHERE id = ?
            """, [self.id_movimentacao])
            conexao.commit()
        elif 'editar' in self.tipo_modificacao:
            id_movimentacao_editar = int(input("Digite o ID da movimentação a ser editada! "))
            self.id_movimentacao_editar = id_movimentacao_editar
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
            SELECT *
            FROM tipo
            WHERE id = ?
            """, [self.id_movimentacao_editar])
            dados = cursor.fetchall()
            razao_troca = input ("Digite o que será editado! ").lower()
            if razao_troca == 'receita': #tirar isso
                for dado in dados:
                    if dado[3] == 'receita':
                        troca = input("O que você deseja editar? ").lower()
                        if troca == 'fonte':
                            nova_fonte = input("Digite a nova fonte ")
                            dado = list(dado)
                            dado[2] = nova_fonte
                            conexao = sqlite3.connect("sistema_de_controle.db")
                            cursor = conexao.cursor()
                            cursor.execute("""
                            UPDATE tipo
                            set receita = ?, fonte = ?, tipo = ?, despesa = ?
                            where id = ? """, [dado[1], dado[2], dado[3], dado[4], self.id_movimentacao_editar])
                            conexao.commit()
                        elif troca == 'receita':
                            nova_fonte = int(input("Digite a nova receita "))
                            dado[1] = nova_fonte
            elif razao_troca == 'despesa':
                for dado in dados:
                    if dado[3] == 'despesa':
                        troca = input("O que você deseja editar? ").lower()
                        if troca == 'fonte':
                            nova_fonte = input("Digite a nova fonte ")
                            dado[2] = nova_fonte
                        elif troca == 'despesa':
                            nova_fonte = int(input("Digite a nova receita "))
                            dado[4] = nova_fonte 

                        conexao = sqlite3.connect("sistema_de_controle.db")
                        cursor = conexao.cursor()
                        cursor.execute("""
                        SELECT *
                        FROM tipo
                        """)
                        dados = cursor.fetchall()
                        print(dados)
                        
            else:
                print("Digite Algo Válido!")
                    


class Visualizar_Movimentacoes:
    def visualizar(self):
        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM tipo """)
        dados = cursor.fetchall()
        print(dados)
