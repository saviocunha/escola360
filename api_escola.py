from flask import Flask, jsonify, request
from datetime import date

# Imports das classes do projeto
from escola360.aluno import Aluno
from escola360.usuarios import Professor, Gestor
from escola360.disciplinas import Disciplina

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