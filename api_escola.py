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
    "proximo_id_aluno": 101, #A. Ferreira - Fiz algumas alterações na rota "cadastrar_alunos" para que o ID seja incrementado automaticamente pelo sistema.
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
    """Informações gerais da API
    ---
    tags:
      - Início
    produces:
      - application/json
    responses:
      200:
        description: API online
        schema:
          type: object
          properties:
            projeto:
              type: string
              example: Escola360 API
            status:
              type: string
              example: Online
    """
    return jsonify(
        {
            "projeto": "Escola360 API",
            "status": "Online"
        }
    )


@app.route ("/alunos", methods=["GET"])
def listar_alunos():
    """Lista todos os alunos cadastrados
    ---
    tags:
      - Alunos
    produces:
      - application/json
    responses:
      200:
        description: Lista de alunos
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 101
              nome:
                type: string
                example: Ana Pereira
              email:
                type: string
                example: ana@escola.com    
    """
    lista = []
    for a in db["alunos"]:
        lista.append({
            "id": a.id_aluno,
            "nome": a.nome,
            "email": a.email

        })
    return jsonify(lista), 200

@app.route("/alunos", methods = ["POST"])
def cadastrar_alunos(): 
    """Cadastra um novo aluno
    ---
    tags:
      - Alunos
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: aluno
        required: true
        description: Dados do aluno a ser matriculado
        schema:
          type: object
          required:
            - email
            - senha
            - cpf
            - telefone 
            - endereco
            - nome
            - nascimento
          properties:
            email:
              type: string
              example: ana@escola.com
            senha:
              type: string
              example: segura123
              description: Minimo de 8 caracteres
            cpf:
              type: string
              example: 111.444.777-35
            telefone:
              type: string
              example: "88999999999"
            endereco:
              type: string
              example: Rua A
            nome:
              type: string
              example: Ana Pereira
            nascimento:
              type: string
              format: date
              example: "2010-05-10"
    responses:
      201:
        description: Aluno matriculado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Aluno matriculado
            id:
              type: integer
              example: 101
      400:
        description: Dados invalidos
        schema:
          type: object
          properties:
            erro:
              type: string
              example: Senha deve ter pelo menos 8 caracteres
    """
    dados = request.get_json(silent=True) or {}
    id_atual = db["proximo_id_aluno"]
    try:
        novo = Aluno(
            id_usuario=len(db["alunos"]) + 1,
            email=dados["email"],
            senha=dados["senha"],
            cpf=dados["cpf"],
            telefone=dados["telefone"],
            endereco=dados["endereco"],
            id_aluno=id_atual,
            nome=dados["nome"],
            data_nascimento=date.fromisoformat(dados["nascimento"]),
        )
        db["alunos"].append(novo)
        db["proximo_id_aluno"] += 1
        return jsonify({"mensagem": "Aluno matriculado!", "id": novo.id_aluno}), 201

    except Exception as e:
        return jsonify({"erro": str(e)}), 400

@app.route("/alunos/<int:id_aluno>", methods=["GET"])
def obter_aluno(id_aluno):
    """Consulta um aluno pelo ID
    ---
    tags:
      - Alunos
    produces:
      - application/json
    parameters:
      - in: path
        name: id_aluno
        type: integer
        required: true
        description: ID do Aluno
        example: 101
    responses:
      200:
        description: Dados do aluno e suas notas
        schema:
          type: object
          properties:
            nome:
              type: string
              example: Ana Pereira
            cpf:
              type: string
              example: 111.444.777-35
            notas:
              type: array
              items:
                type: number
                example: 9.0
      404:
        description: Aluno não encontrado
        schema:
          type: object
          properties:
            erro:
              type: string
              example: Aluno não encontrado
    """
    aluno = next((a for a in db["alunos"] if a.id_aluno == id_aluno), None)
    if aluno:
        return jsonify(
            {
                "nome": aluno.nome,
                "cpf": aluno.cpf,
                "notas": [n.valor for n in aluno.consultar_nota()],
            }
        )
    return jsonify({"erro": "Aluno não encontrado"}), 404

if __name__ == '__main__':
    app.run(debug=True)