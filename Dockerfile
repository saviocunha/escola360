# Usa uma imgagem oficial do Python, bem leve (alpine ou slim)

FROM python:3.12-slim

# Copia o binario oficial do uv (versao pinada para builds reproduziveis)
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /uvx /bin/

WORKDIR /app

# Configurações de ambiente recomendadas para rodar o 'uv' dentro de containers Docker:
# - UV_COMPILE_BYTECODE=1: Pré-compila arquivos .py para .pyc, acelerando a inicialização da aplicação
# - UV_LINK_MODE=copy: Copia os pacotes em vez de usar hardlinks (evita falhas entre diferentes sistemas de arquivos/camadas)
# - UV_PYTHON_DOWNLOADS=never: Obriga o uv a usar o Python já instalado na imagem, sem baixar novas versões
ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

# Copia primeiro apenas os arquivos de definição e trava de dependências.
COPY pyproject.toml uv.lock ./

# Instala as dependências do projeto:
# - --frozen: Garante que as versões exatas do 'uv.lock' sejam usadas, falhando se houver divergência
# - --no-group dev: Ignora pacotes de desenvolvimento (linters, testes, etc.), reduzindo o tamanho da imagem final
RUN uv sync --frozen --no-group dev

# Copia o restante do codigo
COPY . .

# Adiciona o ambiente virtual (.venv) criado pelo uv ao início do PATH do sistema.
# Assim, comandos como 'python' executam diretamente o interpretador e as bibliotecas do projeto.
ENV PATH="/app/.venv/bin:$PATH"

# Comando padrão executado quando o container iniciar (roda o módulo principal da aplicação)
CMD ["python", "-m", "escola360.main"]
