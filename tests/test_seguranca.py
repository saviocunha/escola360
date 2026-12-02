from datetime import date
import pytest

# Importa as classes principais do domínio do sistema escola360 que serão testadas
from escola360.aluno import Aluno
from escola360.aluno import Aluno
from escola360.disciplinas import Disciplina
from escola360.usuarios import Professor


# =====================================================================
# FUNÇÕES AUXILIARES (Helpers)
# Facilitam a criação de objetos padrão para evitar repetição de código
# nos testes unitários.
# =====================================================================


def _prof(senha: str = "segura123") -> Professor:
    """
    Cria e retorna uma instância padrão da classe Professor para ser usada nos testes.
    Permite customizar a senha para testar regras de validação.
    """

    return Professor(
        id_usuario=1, email="prof@escola.com", senha=senha,
        cpf="529.982.247-25", telefone="88985243285", endereco="Rua A",
        id_professor=1, nome="Ana Maria", data_nascimento=date(1990, 1, 1),
    )


# =====================================================================
# SUÍTE DE TESTES UNITÁRIOS (Pytest)
# =====================================================================

def _aluno() -> Aluno:
    """
    Cria e retorna uma instância padrão da classe Aluno para ser usada nos testes.
    """
    return Aluno(
        id_usuario=2, email="aluno@escola.com", senha="segura123",
        cpf = "111.444.777-35", telefone="88985243286", endereco= "Rua B",
        id_aluno=1, nome="Aluno Teste", data_nascimento=date(2010, 5, 10),
    )

def test_login_certo(): # Testa o sucesso no login
    assert _prof().fazer_login("prof@escola.com", "segura123") is True


def test_login_errado(): # Testa a falha de autenticação
    assert _prof().fazer_login("prof@escola.com", "errada") is False #False


def test_cpf_invalido(): # Testa se o sistema levanta um erro ao receber um CPF em formato inválido
    with pytest.raises(ValueError):
        p = _prof()
        p.cpf = "111"

def test_senha_curta_rejeitada_na_criacao():
    """
    Valida a regra de negócio de segurança: senhas abaixo do tamanho mínimo
    devem impedir a criação do usuário e lançar um ValueError.
    """
    with pytest.raises(ValueError):
        _prof(senha="123")

def test_login_email_case_insensitive():
    """
    Verifica se o login ignora diferenças entre letras maiúsculas e minúsculas
    no e-mail informado pelo usuário (case-insensitive).
    """
    # O e-mail cadastrado é "prof@escola.com", mas o teste tenta logar em caixa alta
    assert _prof().fazer_login("PROF@ESCOLA.COM", "segura123") is True