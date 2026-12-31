import sqlite3
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

class Usuario:
    # A pessoa vai cadastrar um usuário para acessar o aplicativo, sendo necessario passar SÓ o nome e o email.
    def __init__(self, nome, email, senha):
        self._nome = nome
        self._email = email
        self._id = 0
        ph = PasswordHasher()
        self._senha = ph.hash(senha)

        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                email TEXT,
                senha TEXT
            )
            """)

        cursor.execute("""
            INSERT INTO usuarios(nome, email, senha)
            VALUES(?,?,?)
        """, [self._nome, self._email, self._senha])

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

    @property
    def senha(self):
        return self._senha
     
    def atualizar_nome(self, novo_nome, id_da_conta_a_ser_alterada):
        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        UPDATE usuarios
        SET nome = ?
        WHERE id = ?; 
        """, 
        (novo_nome, id_da_conta_a_ser_alterada))
        conexao.commit()
        conexao.close()
    
        
    def atualizar_email(self, novo_email, id_da_conta_a_ser_alterada):
        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        UPDATE usuarios
        SET email = ?
        WHERE id = ?; 
        """, 
        (novo_email, id_da_conta_a_ser_alterada))
        conexao.commit()
        conexao.close()


    def atualizar_senha(self, nova_senha, id_da_conta_a_ser_alterada):
        ph = PasswordHasher()
        self._senha = ph.hash(nova_senha)

        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        UPDATE usuarios
        SET senha = ?
        WHERE id = ?; 
        """, 
        (self._senha, id_da_conta_a_ser_alterada))
        conexao.commit()
        conexao.close()

        

class Autenticacao:
    def __init__(self, senha):
        self.senha = senha
        self.acesso_permitido = None

    def validar_autenticacao(self, usuario):
        conexao = sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT senha
        FROM usuarios
        WHERE id = ?
        """, [usuario.id_usuario])
        dados = cursor.fetchone()  
        ph = PasswordHasher()
        try:
            ph.verify(dados[0], self.senha)
            self.acesso_permitido = usuario.id_usuario
        except VerifyMismatchError:
            return 'Senha incorreta!'
        conexao.close()

class Movimentacoes:
    #Cria uma movimentação para um Usuario Especifico

    def __init__(self, Usuario):
        self.usuario = Usuario

    def criando_receita(self, receita, fonte):
        try:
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
            return("A receita deve ser um número do tipo INTEIRO!")

    def criando_despesa(self, valor_despesa, destino):
        try:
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
            """, [valor_despesa, destino, "despesa", self.usuario.id_usuario])
            conexao.commit()
            conexao.close()
        except:
            return ("A despesa deve ser um número do tipo INTEIRO!")

                


class Modificacao:
    # Exclui uma movimentação com base no id do usuario que foi informado
    # e na tabela informada.
    def __init__(self, tipo_modificacao, id_movimentacao_usuario):
        self.tipo_modificacao = tipo_modificacao
        self.id_movimentacao_usuario = id_movimentacao_usuario

    def excluir_movimentacao(self, tabela_selecionada):
        self.tipo_modificacao = self.tipo_modificacao.lower()
        if 'excluir' in self.tipo_modificacao or 'deletar' in self.tipo_modificacao or 'apagar' in self.tipo_modificacao:
            try:
                tabela_selecionada = tabela_selecionada.lower()
                conexao = sqlite3.connect("sistema_de_controle.db")
                cursor = conexao.cursor()
                cursor.execute(f"""
                SELECT *
                FROM {tabela_selecionada}
                WHERE id_usuario = ?
                """, [self.id_movimentacao_usuario]
                )
                retorno = cursor.fetchall()
                if retorno != []:
                    cursor.execute(f"""
                    DELETE
                    FROM {tabela_selecionada}
                    WHERE id_usuario = ?
                    """, [self.id_movimentacao_usuario])
                    conexao.commit()
                    conexao.close()
                    return ('Exclusão realizada com sucesso!')
                else:
                    return ("Não foi encontrado nenhum dado com este ID na tabela informada!")
            except ValueError:
                return ("O id da movimentação a ser excluida deve ser do tipo INT")



    def editar_movimentacao (self, tabela_selecionada, troca, nova_fonte = None, nova_receita = None, nova_despesa = None, novo_destino = None):
        self.tipo_modificacao = self.tipo_modificacao.lower()
        if 'editar' in self.tipo_modificacao or 'alterar' in self.tipo_modificacao or 'modificar' in self.tipo_modificacao:
            try:
                tabela_selecionada = tabela_selecionada.lower()
                self.id_movimentacao_editar = self.id_movimentacao_usuario
                conexao = sqlite3.connect("sistema_de_controle.db")
                cursor = conexao.cursor()
                cursor.execute(f"""
                SELECT *
                FROM {tabela_selecionada}
                WHERE id_usuario = ?
                """, [self.id_movimentacao_editar])
                dados = cursor.fetchall()
                for dado in dados:
                    if troca == 'fonte':
                        dado = list(dado)
                        dado[2] = nova_fonte
                        conexao = sqlite3.connect("sistema_de_controle.db")
                        cursor = conexao.cursor()
                        try:
                            cursor.execute(f"""
                            UPDATE {tabela_selecionada}
                            set receita = ?, fonte = ?, tipo = ?, id_usuario = ?
                            where id_usuario = ? """, [dado[1], dado[2], dado[3], dado[4], self.id_movimentacao_editar])
                            conexao.commit()
                            conexao.close()
                            return('A Fonte foi alterada!')
                        except:
                            return ("Tabelas de Despesas não possuem fonte!")
                    elif troca == 'receita':
                        try:
                            if nova_receita > 0:
                                dado = list(dado)
                                dado[1] = nova_receita
                                conexao = sqlite3.connect("sistema_de_controle.db")
                                cursor = conexao.cursor()
                                try:
                                    cursor.execute(f"""
                                    UPDATE {tabela_selecionada}
                                    set receita = ?, fonte = ?, tipo = ?
                                    where id_usuario = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                                    conexao.commit()
                                    conexao.close()
                                    return('A receita foi alterada!')
                                except:
                                    return("Não é possível alterar uma receita em uma tabela de despesa!")
                            else:
                                return("A nova receita não pode ser menor/igual a 0!")
                        except ValueError:
                            return("A receita deve ser um número inteiro")
                    elif troca == 'despesa':
                        try:
                            if nova_despesa > 0:
                                dado = list(dado)
                                dado[1] = nova_despesa
                                conexao = sqlite3.connect("sistema_de_controle.db")
                                cursor = conexao.cursor()
                                try:
                                    cursor.execute(f"""
                                    UPDATE {tabela_selecionada}
                                    set despesa = ?, destino = ?, tipo = ?
                                    where id_usuario = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                                    conexao.commit()
                                    conexao.close()
                                    return ("A despesa foi alterada!")
                                except:
                                    return("Não é possível alterar uma despesa em uma tabela de receita!")
                            else:
                                return("A nova despesa não pode ser menor/igual a 0!")
                        except:
                            return("A despesa deve ser um numero inteiro")
                    elif troca == 'destino':
                        dado = list(dado)
                        dado[2] = novo_destino
                        conexao = sqlite3.connect("sistema_de_controle.db")
                        cursor = conexao.cursor()
                        try:
                            cursor.execute(f"""
                            UPDATE {tabela_selecionada}
                            set despesa = ?, destino = ?, tipo = ?
                            where id_usuario = ? """, [dado[1], dado[2], dado[3], self.id_movimentacao_editar])
                            conexao.commit() 
                            conexao.close()
                            return ("O destino foi alterada!")
                        except:
                            return ("Tabelas de Receita não possuem destino!")
                    else:
                        return ("Digite algo válido!")
            except ValueError:
                return ("O ID da movimentação a ser editada DEVE ser do tipo INT!")                


class Visualizar_Movimentacoes:
    # Essa classe será responsável por mostrar TODAS as movimentações disponíveis.
    def visualizar_despesa(self):
        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM despesa """)
        dados = cursor.fetchall()
        return dados    

    def visualizar_receita(self):
        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM receita """)
        dados = cursor.fetchall()
        return dados

    def visualizar_usuario(self):
        conexao =  sqlite3.connect("sistema_de_controle.db")
        cursor = conexao.cursor()
        cursor.execute("""
        SELECT *
        FROM usuarios """)
        dados = cursor.fetchall()
        return dados

    
    