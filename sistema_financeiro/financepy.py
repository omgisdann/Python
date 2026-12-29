import sqlite3

class Usuario:
    # A pessoa vai cadastrar um usuário para acessar o aplicativo, sendo necessario passar SÓ o nome e o email.
    def __init__(self, nome, email):
        self._nome = nome
        self._email = email
        self._id = 0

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

        self._id = cursor.lastrowid 
        
        conexao.commit()
        conexao.close()

    
    @property
    def nome(self):
        return self._nome

    @property
    def email(self):
        return self._email

    @property
    def id_usuario(self):
        return self._id
    
    @nome.setter
    def nome(self, novo_nome):
        self._nome = novo_nome

    @email.setter
    def email(self, novo_email):
        self._email = novo_email
    

class Movimentacoes:
    #Cria uma movimentação para um Usuario Especifico
    def __init__(self, tipo_movimentacao, Teste_Usuario):
        self.usuario = Teste_Usuario 
        tipo_movimentacao = tipo_movimentacao.lower()
        self.pergunta_inicial = tipo_movimentacao
        if self.pergunta_inicial == 'receita':
            try:
                receita = int(input("Informe uma receita "))
                fonte =   input("Origem da receita: ").lower()
                conexao = sqlite3.connect("sistema_de_controle.db")
                cursor = conexao.cursor()
                cursor.execute("PRAGMA foreign_keys = ON")
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS receita (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        receita INT,
                        fonte TEXT,
                        tipo TEXT,
                        id_usuario INTEGER,
                        FOREIGN KEY (id_usuario) REFERENCES usuarios(id)
                    )
                    """)
                cursor.execute("""
                    INSERT INTO receita (receita, fonte, tipo, id_usuario)
                    VALUES(?,?,?,?)
                """, [receita, fonte, "receita", self.usuario.id_usuario])
                conexao.commit()
                conexao.close()
            except:
                print("A receita deve ser um número do tipo INTEIRO!")
        else:
            try:
                despesa = int(input("Informe uma despesa "))
                destino =   input("Origem da despesa: ").lower()
                conexao = sqlite3.connect("sistema_de_controle.db")
                cursor = conexao.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS despesa (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        despesa INT,
                        destino TEXT,
                        tipo TEXT,
                        id_usuario INTEGER,
                        FOREIGN KEY (id_usuario) REFERENCES usuarios(id)
                    )
                    """)
                cursor.execute("""
                    INSERT INTO despesa (despesa, destino, tipo, id_usuario)
                    VALUES(?,?,?,?)
                """, [despesa, destino, "despesa", self.usuario.id_usuario])
                conexao.commit()
                conexao.close()
            except:
                print("A despesa deve ser um número do tipo INTEIRO!")


class Modificacao:
    # Essa classe permite tanto a EDIÇÃO, quanto a EXCLUSÃO de um dado específico.
    def __init__(self, tipo_modificacao, id_movimentacao):
        """
        id_movimentacao: Informe o id da movimentação a ser alterada!.

        """
        tipo_modificacao = tipo_modificacao.lower()
        self.tipo_modificacao = tipo_modificacao
        if 'excluir' in self.tipo_modificacao or 'deletar' in self.tipo_modificacao or 'apagar' in self.tipo_modificacao:
            try:
                self.id_movimentacao = id_movimentacao
                tabela_selecionada = input("Digite a tabela a ser modificada! ").lower()
                conexao = sqlite3.connect("sistema_de_controle.db")
                cursor = conexao.cursor()
                cursor.execute(f"""
                DELETE
                FROM {tabela_selecionada}
                WHERE id = ?
                """, [self.id_movimentacao])
                print('Exclusão realizada com sucesso!')
                conexao.commit()
                conexao.close()
            except ValueError:
                print("O id da movimentação a ser excluida deve ser do tipo INT")
        elif 'editar' in self.tipo_modificacao:
            try:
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
                            set receita = ?, fonte = ?, tipo = ?, id_usuario = ?
                            where id = ? """, [dado[1], dado[2], dado[3], dado[4], self.id_movimentacao_editar])
                            print("A fonte de receita foi alterada!")
                            conexao.commit()
                            conexao.close()
                        except:
                            print("Tabelas de Despesas não possuem fonte!")
                    elif troca == 'receita':
                        try:
                            nova_receita = int(input("Digite a nova receita "))
                            if nova_receita > 0:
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
                                    conexao.close()
                                except:
                                    print("Não é possível alterar uma receita em uma tabela de despesa!")
                            else:
                                print("A nova receita não pode ser menor/igual a 0!")
                        except ValueError:
                            print("A receita deve ser um número inteiro")
                    elif troca == 'despesa':
                        try:
                            nova_despesa = int(input("Digite a nova despesa "))
                            if nova_despesa > 0:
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
                                    conexao.close()
                                except:
                                    print("Não é possível alterar uma despesa em uma tabela de receita!")
                            else:
                                print("A nova despesa não pode ser menor/igual a 0!")
                        except:
                            print("A despesa deve ser um numero inteiro")
                    elif troca == 'destino':
                        novo_destino = input("Digite o novo destino ")
                        dado = list(dado)
                        dado[2] = novo_destino
                        conexao = sqlite3.connect("sistema_de_controle.db")
                        cursor = conexao.cursor()
                        conexao.close()
                        try:
                            cursor.execute(f"""
                            UPDATE {tabela_selecionada}
                            set despesa = ?, destino = ?, tipo = ?
                            where id = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                            print("O destino foi alterado!")
                            conexao.commit() 
                            conexao.close()
                        except:
                            print("Tabelas de Receita não possuem destino!")
                    else:
                        print("Digite algo válido!")
            except ValueError:
                print("O ID da movimentação a ser editada DEVE ser do tipo INT!")                


class Visualizar_Movimentacoes:
    # Essa classe será responsável por mostrar TODAS as movimentações disponíveis.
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



        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM usuarios """)
        dados = cursor.fetchall()
        print(dados)

    