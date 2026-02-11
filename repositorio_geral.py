import sqlite3
import os
import sys

class Repositorio:
    def __init__(self):
        if getattr(sys, 'frozen', False):
            diretorio = os.path.dirname(sys.executable)
        else:
            diretorio = os.path.dirname(os.path.abspath(__file__))
            
        self.caminho_banco = os.path.join(diretorio, "oficina.db")
        self.criar_tabela_caso_nao_exista()

    def conectar(self):
        return sqlite3.connect(self.caminho_banco)

    def criar_tabela_caso_nao_exista(self):
        banco = self.conectar()
        cursor = banco.cursor()
        cursor.execute(
            """
                CREATE TABLE IF NOT EXISTS clientes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    telefone TEXT NOT NULL,
                    cpf TEXT NOT NULL,
                    endereco TEXT NOT NULL,
                    servicos TEXT,
                    situacao TEXT,
                    data TEXT
                )
            """
        )
        banco.commit()
        banco.close()

    def adicao_data(self):
        banco = self.conectar()
        cursor = banco.cursor()

        sql_formula = """
            ALTER TABLE clientes ADD COLUMN data TEXT
        """
        cursor.execute(sql_formula)

        banco.commit()
        banco.close()

    def cadastrar(self, cliente):
        banco = self.conectar()
        cursor = banco.cursor()

        sql_formula = """
        INSERT INTO clientes (nome, cpf, telefone, endereco, servicos, situacao, data)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
        valores = (cliente.nome, cliente.cpf, cliente.telefone, cliente.endereco,
        cliente.servico, cliente.situacao, cliente.data)
        cursor.execute(sql_formula, valores)

        banco.commit()
        banco.close()
    
    def get_banco(self, pesquisa):
        banco = self.conectar()
        cursor = banco.cursor()

        if pesquisa == None:
            sql_formula = "SELECT * FROM clientes"
            cursor.execute(sql_formula)
            clientes = cursor.fetchall()
            banco.close()

            return clientes
        else:
            sql_formula = "SELECT * FROM clientes WHERE nome LIKE ? OR cpf LIKE ?"
            pesquisa = f"%{pesquisa}%"
            cursor.execute(sql_formula, (pesquisa, pesquisa))
            clientes = cursor.fetchall()
            banco.close()

            return clientes
    
    def buscar_por_id(self, id):
        banco = self.conectar()
        cursor = banco.cursor()

        sql_formula = "SELECT * FROM clientes WHERE id = ?"
        cursor.execute(sql_formula, (id,))

        resultado = cursor.fetchone()

        banco.close()

        return resultado
    
    def salvar_edicao(self, cliente_atualizado, id):
        banco = self.conectar()
        cursor = banco.cursor()

        sql_formula = """
            UPDATE clientes
            SET nome = ?, cpf = ?, telefone = ?, endereco = ?, servicos = ?, data = ?
            WHERE id = ?
        """

        valores = (cliente_atualizado.nome, cliente_atualizado.cpf, 
                   cliente_atualizado.telefone, cliente_atualizado.endereco,
                     cliente_atualizado.servico, cliente_atualizado.data, id)
        
        cursor.execute(sql_formula, valores)

        banco.commit()
        banco.close()

    def mudar_situacao(self, id):
        banco = self.conectar()
        cursor = banco.cursor()
        cliente = self.buscar_por_id(id)
        situacao = cliente[6]

        sql_formula = "UPDATE clientes SET situacao = ? WHERE id = ?"
        if situacao == 'Em aberto':
            valores = ("Fechado", id)
        else:
            valores = ("Em aberto", id)

        cursor.execute(sql_formula, valores)
        banco.commit()
        banco.close()

