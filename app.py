from flask import *
import webview
import threading
from entidade.cliente import Cliente
from repository.repositorio_geral import Repositorio
from pdf.pdf import Pdf
import os
import sys

def resource_path(relative_path):
    """ Retorna o caminho absoluto para o recurso, para o PyInstaller """
    base_path = getattr(sys, '_MEIPASS', os.path.abspath("."))
    return os.path.join(base_path, relative_path)

app = Flask(__name__, 
            template_folder=resource_path('templates'),
            static_folder=resource_path('static'))

repositorio = Repositorio()

@app.route("/")
def index():
    return render_template("index.html")

def start_flask():
    app.run(host="127.0.0.1", port=5000, debug=False)

@app.route('/cadastrar_cliente', methods=['POST'])
def cadastrar_cliente():
    nome = request.form.get('nome')
    telefone = request.form.get('telefone')
    cpf = request.form.get('cpf')
    endereco = request.form.get('endereco')
    servico = request.form.get('servico')
    situacao = "Em aberto"
    data = request.form.get('data')

    novo_cliente = Cliente(nome, cpf, telefone, endereco, servico, situacao, data)

    repositorio.cadastrar(novo_cliente)
    return redirect('/')

@app.route('/gerar_recibo/<int:id>', methods=['GET'])
def gerar_recibo(id):
    cliente = repositorio.buscar_por_id(id)
    cursor_pdf = Pdf(cliente)
    
    return cursor_pdf.criacao_do_recibo()

@app.route('/mudar_situacao/<int:id>', methods=['GET'])
def mudar_situacao(id):
    repositorio.mudar_situacao(id)
    return redirect('/ir_para_visualizacao')

@app.route('/voltar_para_tela_inicial', methods=['GET'])
def voltar_para_tela_inicial():
    return redirect('/')

@app.route('/ir_para_cadastro', methods=['GET'])
def ir_para_cadastro():
    return render_template('cadastro.html')

@app.route('/ir_para_visualizacao', methods=['GET'])
def ir_para_visualizacao():
    pesquisa = request.args.get('pesquisa')
    dados = repositorio.get_banco(pesquisa)
    return render_template('visualizacao.html', clientes=dados)

@app.route('/editar_cliente/<int:id>', methods=['GET'])
def editar_cliente(id):
    resultado = repositorio.buscar_por_id(id)
    return render_template('edicao.html', cliente=resultado)

@app.route('/salvar_edicao', methods=['POST'])
def salvar_edicao():
    nome = request.form.get('nome')
    telefone = request.form.get('telefone')
    cpf = request.form.get('cpf')
    endereco = request.form.get('endereco')
    id = request.form.get('id')
    servico = request.form.get('servico')
    data = request.form.get('data')

    cliente_atualizado = Cliente(nome, cpf, telefone, endereco, servico, "Em aberto", data)

    repositorio.salvar_edicao(cliente_atualizado, id)

    return redirect('/ir_para_visualizacao')

@app.route('/ver_servico/<int:id>', methods=['GET'])
def ver_servico(id):
    cliente = repositorio.buscar_por_id(id)
    return render_template('servico.html', cliente=cliente)

if __name__ == "__main__":
    threading.Thread(target=start_flask, daemon=True).start()
    webview.create_window("Oficina Panorama", "http://127.0.0.1:5000", maximized=True)
    webview.start()
