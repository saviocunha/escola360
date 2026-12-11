from flask import Flask, jsonify, request
from datetime import date

from flasgger import Swagger


# Imports das classes do projeto
from escola360.aluno import Aluno
from escola360.usuarios import Professor
from escola360.disciplinas import Disciplina


# APIREST Escola360
app = Flask(__name__)

# --- CONFIGURAÇÃO DA DOCUMENTAÇÃO SWAGGER ---
swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "Escola360 API",
        "description": "Documentação interativa dos endpoints da API Escola360.",
        "version": "1.0.0",
    },
    "basePath": "/",
    "schemes": ["http"],
    "tags": [
        {"name": "Início", "description": "Informações gerais da API"},
        {"name": "Alunos", "description": "Cadastro e consulta de alunos"},
        {"name": "Disciplinas", "description": "Consulta da grade curricular"},
        {"name": "Notas", "description": "Lançamento de notas"},
        {"name": "Autenticação", "description": "Login de usuários"},
    ],
}

Swagger(app, template=swagger_template)




# --- BANCO DE DADOS EM MEMÓRIA (Para testes iniciais) ---
# Aqui conectaremos o banco de dados no futuro.

db = {
    "alunos": [],
    "disciplinas": [Disciplina(1, "Matemática")],
    "professores": [
        Professor(
            id_usuario=10,
            email="prof@escola.com",
            senha="segura123",
            cpf="529.982.247-25",
            telefone="9999",
            endereco="Rua X",
            id_professor=1,
            nome="Dr. Newton",
            data_nascimento=date(1980, 1, 1),
        )
    ],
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


@app.route ("/alunos", methods=["GET"])
def listar_alunos():
    """Lista os alunos matrículados"""
    lista = []
    for a in db["alunos"]:
        lista.append({
            "id": a.id_aluno,
            "nome": a.nome,
            "email": a.email

        })
    return jsonify(lista), 200



if __name__ == '__main__':
    app.run(debug=True)