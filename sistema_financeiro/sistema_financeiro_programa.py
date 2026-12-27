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
            fonte =   input("Origem da receita: ").lower()
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS receita(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    receita INT,
                    fonte TEXT,
                    tipo TEXT
                )
                """)
            cursor.execute("""
                INSERT INTO receita (receita, fonte, tipo)
                VALUES(?,?,?)
            """, [receita, fonte, "receita"])
            conexao.commit()
            conexao.close()
        else:
            despesa = int(input("Informe uma despesa "))
            destino =   input("Origem da despesa: ").lower()
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS despesa (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    despesa INT,
                    destino TEXT,
                    tipo TEXT
                )
                """)
            cursor.execute("""
                INSERT INTO despesa (despesa, destino, tipo)
                VALUES(?,?,?)
            """, [despesa, destino, "despesa"])
            conexao.commit()
            conexao.close()


class Modificacao:
    def __init__(self, tipo_modificacao):
        tipo_modificacao = tipo_modificacao.lower()
        self.tipo_modificacao = tipo_modificacao
        if 'excluir' in self.tipo_modificacao or 'deletar' in self.tipo_modificacao or 'apagar' in self.tipo_modificacao:
            id_movimentacao = int(input("Digite o ID da movimentação a ser excluida! "))
            self.id_movimentacao = id_movimentacao
            tabela_selecionada = input("Digite a tabela a ser modificada! ").lower()
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute(f"""
            DELETE
            FROM {tabela_selecionada}
            WHERE id = ?
            """, (self.id_movimentacao))
            conexao.commit()
        elif 'editar' in self.tipo_modificacao:
            id_movimentacao_editar = int(input("Digite o ID da movimentação a ser editada! "))
            tabela_selecionada = input("Digite a tabela a ser modificada! ").lower()
            self.id_movimentacao_editar = id_movimentacao_editar
            conexao = sqlite3.connect("sistema_de_controle.db")
            cursor = conexao.cursor()
            cursor.execute(f"""
            SELECT *
            FROM {tabela_selecionada}
            WHERE id = ?
            """, [self.id_movimentacao_editar])
            dados = cursor.fetchall()
            for dado in dados:
                troca = input("O que você deseja editar? ").lower()
                if troca == 'fonte':
                    nova_fonte = input("Digite a nova fonte ")
                    dado = list(dado)
                    dado[2] = nova_fonte
                    conexao = sqlite3.connect("sistema_de_controle.db")
                    cursor = conexao.cursor()
                    try:
                        cursor.execute(f"""
                        UPDATE {tabela_selecionada}
                        set receita = ?, fonte = ?, tipo = ?
                        where id = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                        print("A fonte de receita foi alterada!")
                        conexao.commit()
                    except:
                        print("Tabelas de Despesas não possuem fonte!")
                elif troca == 'receita':
                    nova_receita = int(input("Digite a nova receita "))
                    dado = list(dado)
                    dado[1] = nova_receita
                    conexao = sqlite3.connect("sistema_de_controle.db")
                    cursor = conexao.cursor()
                    try:
                        cursor.execute(f"""
                        UPDATE {tabela_selecionada}
                        set receita = ?, fonte = ?, tipo = ?
                        where id = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                        print('A receita foi alterada!')
                        conexao.commit()
                    except:
                        print("Não é possível alterar uma receita em uma tabela de despesa!")
                elif troca == 'despesa':
                    nova_despesa = int(input("Digite a nova despesa "))
                    dado = list(dado)
                    dado[1] = nova_despesa
                    conexao = sqlite3.connect("sistema_de_controle.db")
                    cursor = conexao.cursor()
                    try:
                        cursor.execute(f"""
                        UPDATE {tabela_selecionada}
                        set despesa = ?, destino = ?, tipo = ?
                        where id = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                        print('A despesa foi alterada!')
                        conexao.commit()
                    except:
                        print("Não é possível alterar uma despesa em uma tabela de receita!")
                elif troca == 'destino':
                    novo_destino = input("Digite o novo destino ")
                    dado = list(dado)
                    dado[2] = novo_destino
                    conexao = sqlite3.connect("sistema_de_controle.db")
                    cursor = conexao.cursor()
                    try:
                        cursor.execute(f"""
                        UPDATE {tabela_selecionada}
                        set despesa = ?, destino = ?, tipo = ?
                        where id = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                        conexao.commit() 
                        conexao.close()
                    except:
                        print("Tabelas de Receita não possuem destino!")
                else:
                    print("Digite algo válido!")
                        


class Visualizar_Movimentacoes:
    def visualizar(self):
        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM despesa """)
        dados = cursor.fetchall()
        print(dados)


        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM receita """)
        dados = cursor.fetchall()
        print(dados)