from datetime import date
from flask import Flask, render_template, request, session, redirect, flash
from database import (consultar_tarefas, inserir_tarefa, buscar_tarefa,
                      concluir_tarefa, alterar_tarefa, apagar_tarefa, reabrir_tarefa)

app = Flask(__name__)
app.secret_key = "dssenai"

ADMIN_EMAIL = "estodolist@gmail.com"
ADMIN_SENHA = "estodo"

@app.route("/") # HomePage - Página Inicial
def home():
    if "login" not in session:
        return redirect ("/login")

    # Usuário logado
    tarefas = consultar_tarefas()
    return render_template("index.html", tarefas=tarefas)

def validar_tarefa(nome, descricao, categoria, prazo, prioridade, prazo_atual=None):
    erros = []

    if len(nome) < 5 or len(nome) > 30 or nome.isdigit():
        erros.append("Nome: deve ter de 5 a 30 caracteres e não pode conter apenas números.")
    if len(descricao) > 100:
        erros.append("Descrição: no máximo 100 caracteres.")
    if len(categoria) < 5 or len(categoria) > 30 or categoria.isdigit():
        erros.append("Categoria: deve ter de 5 a 30 caracteres e não pode conter apenas números.")
    if prioridade not in ("ALTA", "MEDIA", "BAIXA"):
        erros.append("Prioridade inválida.")

    try:
        data = date.fromisoformat(prazo)
        if data < date.today() and data.isoformat() != prazo_atual:
            erros.append("Prazo: a data não pode ser no passado.")
    except (ValueError, TypeError):
        erros.append("Prazo: informe uma data válida.")
    return erros
# -----------------------------------------------
# Rota de login
@app.route("/login", methods=["GET", "POST"])
def login():
    if "login" in session:
        return redirect("/")
    
    if request.method == "GET":
        return render_template("login.html")

    # POST
    email = request.form.get("email") # Pegando o email que estava no form HTML
    senha = request.form.get("senha") # Está informação está no atributo name

    if email == ADMIN_EMAIL and senha == ADMIN_SENHA:
        session["login"] = True 
        return redirect('/') # Redireciona para a rota
    else:
        return render_template ("login.html", msgerro = "E-mail ou senha estão incorretos!")

# ------------------------------------------------
#Rota Logout
@app.route("/logout")
def logout():
    session.clear() #Apaga a lista sessão
    flash("Você saiu do sistema!")
    return redirect("/login")

# Rota formulário
CATEGORIAS = ["Escola", "Trabalho", "Projetos", "Pessoal", "Vôlei", "Outros"]

@app.route("/adicionar", methods=["GET", "POST"])
def adicionar():
    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, dados={}, erros=[])

    # POST: ler o que veio do formulário
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    data_prazo = request.form.get("data_prazo", "")
    prioridade = request.form.get("prioridade", "")

    # validar os campos aqui
    erros = validar_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS, dados=request.form, erros=erros)

    # gravar no banco aqui
    if inserir_tarefa(nome_tarefa, descricao, categoria, data_prazo, prioridade):
        flash("Tarefa adicionada com sucesso!")
    else:
        flash("Não foi possível salvar. Confira a conexão com o banco.")
    return redirect("/")

# ------------------------------------------------
# Tratamento do erro - Código 404
@app.errorhandler(404)
def not_found(erro):
    return render_template("erro404.html")

# ------------------------------------------------
# Criar rota que conclui tarefas
@app.route("/concluir/<int:idtarefa>", methods=["POST"])
def concluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None or tarefa["status"] == "Concluída":
        flash("Não há o que concluir nessa tarefa.")
    elif concluir_tarefa(idtarefa):
        flash("Tarefa concluída. bom trabalho!")
    else:
        flash("Não foi possível concluir a tarefa.")
    return redirect("/")

# Passo 7: a rota excluir entra aqui
@app.route("/excluir/<int:idtarefa>", methods=["GET", "POST"])
def excluir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tareda não encontrada.")
        return redirect("/")
    if request.method =="GET":
        return render_template("confirmar_exclusao.html", tarefa=tarefa)
    apagar_tarefa(idtarefa)
    flash("Tarefa excluída.")
    return redirect("/")

# ------------------------------------------------
# Criar rota que abre o formulário de edição
@app.route("/editar/<int:idtarefa>", methods=["GET", "POST"])
def editar(idtarefa):
    tarefa = buscar_tarefa(idtarefa)
    if tarefa is None:
        flash("Tarefa não encontrada.")
        return redirect("/")

    if request.method == "GET":
        return render_template("formulario.html", categorias=CATEGORIAS, 
                               dados=tarefa, erros=[])

    # Passo 5: ler o POST aqui
    # POST: nome vazio mantém o valor atual
    nome_tarefa = request.form.get("nome_tarefa", "").strip()
    nome_tarefa = nome_tarefa or tarefa["nome_tarefa"]
    descricao = request.form.get("descricao", "").strip()
    categoria = request.form.get("categoria", "").strip()
    prazo_atual = tarefa["data_prazo"].isoformat()
    data_prazo = request.form.get("data_prazo", "") or prazo_atual
    prioridade = request.form.get("prioridade", "")

    # Passo 6: validar os campos aqui
    erros = validar_tarefa(nome_tarefa, descricao, categoria,
                           data_prazo, prioridade, prazo_atual)
    if erros:
        return render_template("formulario.html", categorias=CATEGORIAS,
                               dados=request.form, erros=erros)
    
    # Passo 7: gravar no banco aqui
    if alterar_tarefa(idtarefa, nome_tarefa, descricao, categoria,
                      data_prazo, prioridade):
        flash("Tarefa atualizada.")
    else:
        flash("Não foi possível atualizar a tarefa.")
    return redirect("/")

# ------------------------------------------------
# Passo 3: proteger as rotas aqui
@app.before_request
def proteger_rotas():
    publicas = ("login", "static")
    if request.endpoint not in publicas and not session.get("login"):
        return redirect("/login")

# ------------------------------------------------
# Reabrir tarefa
@app.route("/reabrir/<int:idtarefa>", methods=["POST"])
def reabrir(idtarefa):
    tarefa = buscar_tarefa(idtarefa)

    if tarefa is None:
        flash("Tarefa não encontrada.")

    elif tarefa["status"].strip().lower() not in ("concluída", "concluida"):
        flash("Essa tarefa não está concluída.")

    elif reabrir_tarefa(idtarefa):
        flash("Tarefa reaberta com sucesso!")

    else:
        flash("Não foi possível reabrir a tarefa.")

    return redirect("/")

# ------------------------------------------------
# Iniciar o servidor
if __name__ == "__main__":
    app.run(debug=True)