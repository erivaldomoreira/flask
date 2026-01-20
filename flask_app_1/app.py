from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco
def conectar_db():
    return sqlite3.connect("usuarios.db")

### Inicio -  Seção de Rotas ###

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/formulario")
def formulario():
    return render_template("formulario.html")

@app.route("/enviar", methods=["POST"])
def enviar():
    nome = request.form["nome"]
    email = request.form["email"]
    # return f"Olá, Seu {nome} e {email} foram recebidos com sucesso." 
    conexao = conectar_db()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   nome TEXT,
                   email TEXT
        )
""" )

    cursor.execute(
        "INSERT INTO usuarios (nome, email) VALUES (?, ?)",
        (nome, email)
    )
    
    conexao.commit()
    conexao.close()
    return redirect("/listar")

@app.route("/listar")
def lista():
    conexao = conectar_db()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()
    conexao.close()

    return render_template("listar.html", usuarios=usuarios)
### Fim -  Seção de Rotas ###

if __name__=="__main__":

    app.run(debug=True)