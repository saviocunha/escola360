from flask import Flask, jsonify, request
from datetime import date

# Imports das classes do projeto
from escola360.aluno import Aluno
from escola360.usuarios import Professor, Gestor
from escola360.disciplinas import Disciplina

# --- BANCO DE DADOS EM MEMÓRIA (Para testes iniciais) ---
# Aqui conectaremos o banco de dados no futuro.

db = {
    "alunos": [],
    "disciplinas": [Disciplina(1, "Matemática", 80)],
    "professores": [Professor(10, "prof@escola.com", "123", "111.222.333-44", "9999", "Rua X", 1, "Dr. Newton")]
}


@app.route ('/')
def home():
    """Rota Inicial - API online"""
    return jsonify(
        {
            "projeto": "Escola360 API",
            "status": "Online"
        }
    )



if __name__ == '__main__':
    app.run(debug=True)