# Escola360 — Dashboard de Acompanhamento Escolar

O Escola360 é uma aplicação de gestão escolar que modela o ecossistema de uma instituição de ensino. Desenvolvido com foco em boas práticas de programação, extensibilidade e manutenibilidade, o sistema oferece uma base sólida para o gerenciamento acadêmico.

> **Aviso:** O sistema ainda está em fase de desenvolvimento.

---

## Sobre o projeto

Visto que, na maior parte das escolas públicas de educação básica, principalmente no interior, o acompanhamento da vida escolar do aluno ainda depende de registros em papel e planilhas isoladas. Ademais, as notas ficam com o professor, a frequência fica na secretaria e os avisos chegam à família por bilhete no caderno. 

Percebemos o quanto a comunicação é fragmentada,  o responsável só descobre que o filho está com notas baixas ou faltando na reunião de fim de bimestre, quando já é tarde para intervir. Do outro lado, o gestor não tem indicadores consolidados para agir sobre evasão e baixo rendimento, e o professor perde horas em tarefas administrativas repetitivas.

Dessa forma, resolvemos centralizar as informações acadêmicas dos alunos e criar um canal de comunicação direto entre a escola, os professores, os alunos e os responsáveis. O sistema reúne em um único lugar: notas, frequência, calendário e avisos, com uma visão diferente para cada perfil, de modo que a informação certa chegue à pessoa certa em tempo real.


- Acesse o site: https://saviocunha.github.io/escola360/

---

## Características Principais

- Gestão de múltiplos tipos de usuários (professores, alunos, responsáveis, gestores)
- Controle completo de notas e frequência
- Sistema de disciplinas curriculares
- Geração de relatórios
- Arquitetura modular e extensível

---
## Possíveis Usos do Escola360

Embora seja um projeto de fins didáticos, o Escola360 já representa um núcleo que pode ser expandido em várias direções:

**1. Backend de um sistema escolar web ou mobile:**
Servir como camada de domínio em uma API (Flask, FastAPI ou Django), expondo endpoints para cadastro de usuários e disciplinas, lançamento de notas, registro de frequência e geração de relatórios.

**2. Ferramenta de acompanhamento pedagógico:**
Permitir que professores e gestores registrem avaliações e presenças em tempo real, gerem relatórios por aluno, turma ou disciplina, e exportem dados em CSV/JSON.

**3. Portal de pais e alunos:**
Alimentar um portal onde responsáveis e alunos acessam informações em tempo real — notificações de ocorrências, agendamento de reuniões e acompanhamento de atividades escolares.

**4. Integração com ERPs escolares:**
Atuar como módulo de "vida acadêmica" (notas, frequências, boletins) e fonte de dados para dashboards de desempenho e evasão escolar.

---

## Visão Geral do Projeto (Backend)

O projeto está organizado em módulos, cada um representando uma parte do domínio:

| Arquivo          | Descrição                                                                                   |
|------------------|---------------------------------------------------------------------------------------------|
| `usuarios.py`    | Classes base (`Usuario`, `Autenticavel`, `GeradorRelatorio`) e papéis de gestão, ensino e acompanhamento (`Professor`, `Gestor`, `Responsavel`). |
| `aluno.py`       | Implementação da classe `Aluno` e seus métodos de consulta de dados acadêmicos.             |
| `disciplinas.py` | Implementação da classe `Disciplina` e seu registro de notas e frequências.                 |
| `avaliacao.py`   | Classes que representam registros acadêmicos (`Nota` e `Frequencia`).                       |
| `relatorios.py`  | Classe simples para o objeto `Relatorio`, usado pelo `Gestor`.                              |
| `main.py`        | Script de demonstração para testar as funcionalidades e relações entre as classes.          |

---

## Como Executar

Pré-requisitos: **Python 3.12+** e **uv** instalado. Na raiz do repositório, execute:

```bash
# Sincroniza as dependências e cria/atualiza o .venv
uv sync

# Executa a demonstração
uv run python -m escola360.main
```

Para rodar os testes e o lint:

```bash
uv run pytest -v
uv run flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
```

Você deverá ver uma saída semelhante a:

```
--- 1. CRIAÇÃO DE ENTIDADES ---
Professor criado: João Silva (ID: 10)
----------------------------------------
--- 2. TESTES DE AUTENTICAÇÃO ---
Login de João Silva: SUCESSO.
Login de João Silva: FALHA (esperado).
----------------------------------------
--- 3. LANÇAMENTO DE NOTAS E VALIDAÇÃO ---
Nota 9.0 em Matemática lançada com sucesso.
Nota 7.5 em Português lançada com sucesso.
Teste de Erro de Nota: SUCESSO. Erro capturado: valor da nota deve estar entre 0 e 10
----------------------------------------
--- 4. TESTES DE FREQUÊNCIA E CÁLCULOS ---
Total de Aulas de Matemática: 5
Presenças: 3 | Faltas: 2
Porcentagem de Frequência: 60.00%
----------------------------------------
--- 5. TESTES DE RELACIONAMENTO ---
Notas registradas para Ana Pereira:
  > Matemática: 9.0 (Prova Mensal)
  > Português: 7.5 (Trabalho)
Notas registradas em Matemática:
  > Aluno: Ana Pereira, Nota: 9.0
```

> Os textos exatos podem variar conforme adaptações no arquivo `main.py`.

---
## API REST

A API está implementada em [`api_escola.py`](api_escola.py) com Flask e documentação interativa gerada pelo Flasgger.

### Documentação

Com o servidor em execução, acesse:

- [Swagger UI](http://127.0.0.1:5000/apidocs/) — documentação interativa com o botão **Try it out**.
- [Especificação JSON](http://127.0.0.1:5000/apispec_1.json) — especificação Swagger usada pela interface.

> Os links acima apontam para o servidor local. Eles só funcionam enquanto a API estiver rodando.

### Como iniciar a API

Na raiz do repositório, execute:

```bash
uv sync
uv run python api_escola.py
```

O servidor ficará disponível em `http://127.0.0.1:5000`.

> Por enquando o banco de dados é em memória. Ao reiniciar o servidor, os alunos e as notas cadastrados são apagados. Se a porta 5000 estiver ocupada, o Flask informará outro endereço.

### Teste rápido pela interface Swagger

Com o servidor em execução, abra [http://127.0.0.1:5000/apidocs/](http://127.0.0.1:5000/apidocs/) no navegador. A interface lista todas as rotas implementadas e permite executá-las sem instalar ferramentas extras.

Para testar qualquer rota:

1. Clique no endpoint desejado (por exemplo, **POST /alunos**) para expandi-lo.
2. Clique em **Try it out**.
3. Preencha os campos de caminho/query ou cole o corpo JSON indicado.
4. Clique em **Execute**.
5. Confira em **Server response** o código de status e o JSON retornado.

> Os exemplos abaixo assumem um servidor recém-iniciado. Se você já cadastrou alunos, o ID gerado pode ser diferente; use o ID retornado no `POST /alunos`.

#### 1. Verificar se a API está online

No Swagger, abra **GET /** e clique em **Try it out → Execute**.

Resposta esperada (`200`):

```json
{
  "projeto": "Escola360 API",
  "status": "Online"
}
```

#### 2. Cadastrar um aluno

No Swagger, abra **POST /alunos**, clique em **Try it out** e cole no corpo:

```json
{
  "email": "ana@escola.com",
  "senha": "segura123",
  "cpf": "111.444.777-35",
  "telefone": "88999999999",
  "endereco": "Rua A",
  "nome": "Ana Pereira",
  "nascimento": "2010-05-10"
}
```

Clique em **Execute**.

Resposta esperada (`201`):

```json
{
  "mensagem": "Aluno matriculado!",
  "id": 101
}
```

> O `id_aluno` é gerado automaticamente pelo servidor. Não envie esse campo no corpo da requisição.

#### 3. Consultar o aluno

No Swagger, abra **GET /alunos/{id_aluno}**, clique em **Try it out**, informe `101` no campo `id_aluno` e clique em **Execute**.

Resposta esperada (`200`):

```json
{
  "nome": "Ana Pereira",
  "cpf": "111.444.777-35",
  "notas": []
}
```

#### 4. Lançar uma nota

No Swagger, abra **POST /notas**, clique em **Try it out** e cole:

```json
{
  "id_aluno": 101,
  "id_disciplina": 1,
  "valor": 9.0,
  "tipo_avaliacao": "Prova"
}
```

Clique em **Execute**.

Resposta esperada (`201`):

```json
{
  "mensagem": "Nota lançada",
  "aluno": "Ana Pereira",
  "valor": 9.0
}
```

#### 5. Conferir a nota no aluno

No Swagger, abra **GET /alunos/{id_aluno}**, informe `101` no campo `id_aluno` e clique em **Execute**.

Resposta esperada (`200`):

```json
{
  "nome": "Ana Pereira",
  "cpf": "111.444.777-35",
  "notas": [9.0]
}
```

#### 6. Atualizar telefone e endereço

No Swagger, abra **PUT /alunos/{id_aluno}**, clique em **Try it out**, informe `101` no campo `id_aluno` e cole no corpo:

```json
{
  "telefone": "11988887777",
  "endereco": "Rua B, 401"
}
```

Clique em **Execute**.

Resposta esperada (`200`):

```json
{
  "status": "Dados atualizados"
}
```

> O telefone deve ter 10 ou 11 dígitos numéricos. A rota não devolve os dados atualizados; use o status `200` como confirmação.

#### 7. Remover o aluno

No Swagger, abra **DELETE /alunos/{id_aluno}**, informe `101` no campo `id_aluno` e clique em **Execute**.

Resposta esperada (`200`):

```json
{
  "mensagem": "Aluno removido"
}
```

### Referência das rotas implementadas

Nas rotas com `{id_aluno}`, substitua pelo número do aluno. Os exemplos abaixo usam o aluno `101` criado no teste rápido. Todas as rotas podem ser executadas em `/apidocs/` pelo botão **Try it out**.

| Método | Rota | Descrição | Sucesso | Erros |
|---|---|---|---|---|
| GET | `/` | Verifica se a API está online | 200 | - |
| GET | `/alunos` | Lista todos os alunos | 200 | - |
| POST | `/alunos` | Cadastra um aluno | 201 | 400 |
| GET | `/alunos/{id_aluno}` | Consulta um aluno pelo ID | 200 | 404 |
| PUT | `/alunos/{id_aluno}` | Atualiza telefone e/ou endereço | 200 | 400, 404 |
| DELETE | `/alunos/{id_aluno}` | Remove um aluno | 200 | 404 |
| GET | `/disciplinas` | Lista as disciplinas | 200 | - |
| POST | `/notas` | Lança uma nota | 201 | 400 |

#### GET /alunos

No Swagger, abra **GET /alunos** e clique em **Try it out → Execute**.

Resposta (`200`) com um aluno cadastrado:

```json
[
  {
    "id": 101,
    "nome": "Ana Pereira",
    "email": "ana@escola.com"
  }
]
```

Sem alunos cadastrados, a resposta é `[]`.

#### POST /alunos

No Swagger, abra **POST /alunos**, clique em **Try it out** e cole no corpo:

```json
{
  "email": "ana@escola.com",
  "senha": "segura123",
  "cpf": "111.444.777-35",
  "telefone": "88999999999",
  "endereco": "Rua A",
  "nome": "Ana Pereira",
  "nascimento": "2010-05-10"
}
```

Campos obrigatórios: `email`, `senha`, `cpf`, `telefone`, `endereco`, `nome` e `nascimento`.

Regras:

- `senha`: mínimo de 8 caracteres.
- `cpf`: CPF válido.
- `nascimento`: formato `AAAA-MM-DD`.
- `telefone`: no cadastro o valor é armazenado como texto; na atualização via `PUT`, precisa ter 10 ou 11 dígitos numéricos.

Resposta (`201`):

```json
{
  "mensagem": "Aluno matriculado!",
  "id": 101
}
```

#### GET /alunos/{id_aluno}

No Swagger, abra **GET /alunos/{id_aluno}**, clique em **Try it out**, informe `101` no campo `id_aluno` e clique em **Execute**.

Resposta (`200`):

```json
{
  "nome": "Ana Pereira",
  "cpf": "111.444.777-35",
  "notas": [9.0]
}
```

Se o aluno não existir (`404`):

```json
{
  "erro": "Aluno não encontrado"
}
```

#### PUT /alunos/{id_aluno}

No Swagger, abra **PUT /alunos/{id_aluno}**, clique em **Try it out**, informe `101` no campo `id_aluno` e cole no corpo (pode enviar um ou os dois campos):

```json
{
  "telefone": "11988887777",
  "endereco": "Rua B, 401"
}
```

Resposta (`200`):

```json
{
  "status": "Dados atualizados"
}
```

Telefone inválido (`400`):

```json
{
  "erro": "Telefone inválido"
}
```

Aluno inexistente (`404`):

```json
{
  "erro": "Aluno não encontrado"
}
```

#### DELETE /alunos/{id_aluno}

No Swagger, abra **DELETE /alunos/{id_aluno}**, clique em **Try it out**, informe `101` no campo `id_aluno` e clique em **Execute**.

Resposta (`200`):

```json
{
  "mensagem": "Aluno removido"
}
```

Aluno inexistente (`404`):

```json
{
  "erro": "Aluno não encontrado"
}
```

#### GET /disciplinas

No Swagger, abra **GET /disciplinas** e clique em **Try it out → Execute**.

Resposta (`200`):

```json
[
  {
    "id": 1,
    "nome": "Matemática"
  }
]
```

#### POST /notas

No Swagger, abra **POST /notas**, clique em **Try it out** e cole no corpo:

```json
{
  "id_aluno": 101,
  "id_disciplina": 1,
  "valor": 9.0,
  "tipo_avaliacao": "Prova"
}
```

Campos obrigatórios: `id_aluno`, `id_disciplina` e `valor`. `tipo_avaliacao` é opcional e usa `"Prova"` como padrão.

Resposta (`201`):

```json
{
  "mensagem": "Nota lançada",
  "aluno": "Ana Pereira",
  "valor": 9.0
}
```

Erros comuns (`400`):

```json
{
  "erro": "Aluno ou disciplina inválidos"
}
```

```json
{
  "erro": "valor da nota deve estar entre 0 e 10"
}
```

### Erros comuns

| Status | Situação | Exemplo de resposta |
|---|---|---|
| 400 | CPF inválido no cadastro | `{"erro": "CPF inválido: '111.111.111-11'"}` |
| 400 | Senha com menos de 8 caracteres | `{"erro": "Senha deve ter pelo menos 8 caracteres"}` |
| 400 | Campo obrigatório ausente | `{"erro": "'email'"}` |
| 400 | Telefone inválido no PUT | `{"erro": "Telefone inválido"}` |
| 400 | Aluno ou disciplina inválidos na nota | `{"erro": "Aluno ou disciplina inválidos"}` |
| 400 | Nota fora do intervalo de 0 a 10 | `{"erro": "valor da nota deve estar entre 0 e 10"}` |
| 404 | Aluno não encontrado | `{"erro": "Aluno não encontrado"}` |

---

## Possiveis usos da nossa API

A Escola360 API atua como uma base centralizada e padronizada para modernizar a rotina escolar. Ao concentrar o cadastro dos estudantes e o registro de avaliações em um único serviço, ela permite que diferentes interfaces (sites, aplicativos ou sistemas internos) consumam e alimentem os mesmos dados em tempo real.

Na prática, a secretaria ganha uma fonte única para gerenciar matrículas e dados cadastrais sem o caos de múltiplas versões de planilhas; os professores passam a registrar avaliações de forma direta e estruturada, alimentando o histórico do aluno em tempo real; e a gestão consegue plugar painéis de indicadores ou até um aplicativo simples para que as famílias acompanhem o boletim pelo celular. 

Por seguir o padrão REST, a solução funciona como um motor silencioso por trás das interfaces, garantindo consistência e agilidade na troca de informações.
Como o projeto atual ainda opera como um protótipo funcional, a transição para um ambiente de produção real exige etapas técnicas bem definidas para sustentar essa operação com segurança.
 
---

## Conceitos de Design e Boas Práticas

Este projeto foi desenvolvido como um modelo de domínio didático, aplicando boas práticas de Programação Orientada a Objetos (POO):

**Herança e polimorfismo**
`Usuario` é a classe base abstrata, enquanto `Gestor`, `Professor`, `Responsavel` e `Aluno` especializam seu comportamento. Interfaces como `Autenticavel` e `GeradorRelatorio` definem contratos claros.

**Encapsulamento**
Atributos privados (`__nome`, `__notas`, `__frequencias` etc.) são expostos via properties, retornando apenas o necessário. As coleções são retornadas como cópias para evitar modificação externa direta.

**Validação de regras de negócio**
Notas limitadas entre 0 e 10, status de frequência restrito a `"P"` ou `"F"`, e-mail com formato mínimo, ID positivo e CPF não vazio.

**Consistência do modelo**
Ao lançar uma nota ou registrar uma frequência, o código atualiza simultaneamente as listas do `Professor`, do `Aluno` e da `Disciplina`, garantindo que todos os lados do relacionamento se mantenham sincronizados.

---

## Banco de Dados

O projeto físico do banco de dados foi desenvolvido com **PostgreSQL**, escolhido por seu suporte robusto, integridade referencial, constraints avançadas e conformidade com os padrões SQL.

**Dominar essa etapa é fundamental, principalmente para quem está aprendento a programar**. Um projeto físico bem feito é essencial para qualquer aplicação séria. Entender a lógica por trás da criação das tabelas, dos relacionamentos, das chaves, ajuda o estudante a desenvolver sistemas mais robustos, organizados e profissionais. Além disso, quando o banco de dados é mal implementado o código do programa (front-end e back-end) fica mais complexo, lento e cheio de "gambiarras" para compensar as falhas na estrutura de dados.
O diagrama abaixo é uma representação simplificada no banco de dados criado para o Escola360. O código SQL e o diagrama lógico estão nos arquivos do projeto.


```mermaid
---
title: Banco de Dados - Escola360
---
graph TD
    USUARIOS[Usuarios] --> ALUNOS[Alunos]
    USUARIOS --> PROFESSORES[Professores]
    USUARIOS --> GESTORES[Gestores]
    USUARIOS --> RESPONSAVEIS[Responsaveis]

    ALUNOS --- TURMAS[Turmas]
    ALUNOS --- RA{Responsavel_Aluno}
    RESPONSAVEIS --- RA

    PROFESSORES --- LOT{Prof_Turma_Lotacao}
    TURMAS --- LOT
    DISCIPLINAS[Disciplinas] --- LOT

    ALUNOS --- NOTAS[Notas]
    ALUNOS --- FREQUENCIAS[Frequencias]

    PROFESSORES --- NOTAS
    PROFESSORES --- FREQUENCIAS

    DISCIPLINAS --- NOTAS
    DISCIPLINAS --- FREQUENCIAS

    USUARIOS --- AVISOS[Avisos]
```

---

## Prototipação da Interface (Wireframe)

Antes do desenvolvimento completo do frontend de qualquer projeto, é uma prática recomendada realizar a prototipação da interface utilizando wireframes. Um wireframe é uma representação visual simplificada da interface de um sistema, utilizada para planejar a organização dos elementos da tela, a navegação entre páginas e a experiência do usuário (UX), sem focar inicialmente em cores, tipografia ou design visual final. No projeto **Escola360**, o processo de criação do wireframe seguiu uma abordagem baseada em **Design Centrado no Usuário (DCU)**, priorizando as necessidades reais dos diferentes perfis que utilizam a plataforma.

### Perfis de Usuário

| Perfil        | Necessidade principal                                                                 |
|---------------|--------------------------------------------------------------------------------------|
| Gestor        | Visão macroscópica da instituição, com acesso a indicadores gerais e ferramentas administrativas. |
| Professor     | Operações acadêmicas rápidas: lançamento de notas, calendário, avisos e registro de frequência.          |
| Aluno         | Consulta de informações acadêmicas: boletim, calendário e avisos.                    |
| Responsável   | Acompanhamento do desempenho do aluno: boletim, frequência e comunicados da escola.  |

#### A identificação desses perfis é essencial para orientar as decisões de design da interface.

### Funcionalidades Principais

- Login e autenticação de usuários
- Gerenciamento de turmas, disciplinas e usuários
- Dashboard com indicadores acadêmicos
- Lançamento de notas e registro de frequência
- Consulta de boletim escolar
- Comunicação escolar (avisos)
- Geração de relatórios

### Estrutura de Navegação (Sitemap)

#### Antes de iniciar o desenho das telas, é importante definir **como o usuário navegará pelo sistema**. Essa estrutura é representada por um **Sitemap**, que demonstra a hierarquia de páginas e a relação entre elas. Essa etapa é essencial para garantir:

- organização da informação
- clareza de navegação
- escalabilidade do sistema

```
Login
 ├── Dashboard Gestor
 │    ├── Gerenciar Usuários
 │    ├── Gerenciar Turmas
 │    ├── Gerenciar Disciplinas
 │    └── Relatórios
 │
 ├── Dashboard Professor
 │    ├── Minhas Turmas
 │    ├── Lançar Notas
 │    ├── Lançar Frequência
 │    └── Comunicação Escolar
 │
 ├── Dashboard Aluno
 │    ├── Boletim Escolar
 │    ├── Calendário de Aulas
 │    └── Mural de Avisos
 │
 └── Dashboard Responsável
      ├── Boletim e Frequência
      ├── Calendário de Aulas
      └── Mural de Avisos
```

## Estruturação de Interface

Nesta etapa, o foco está na **organização dos elementos na tela**, sem preocupação inicial com cores, tipografia ou design visual final. 
O wireframe utiliza **caixas, linhas e blocos estruturais** para representar os componentes da interface.

Em geral, um wireframe deve apresentar:

- Estrutura geral da página
- Menus de navegação
- Botões principais
- Campos de formulário
- Listas e tabelas
- Indicadores e dashboards

#### O wireframe do Escola360 adotou as seguintes diretrizes estruturais:

- Dashboards com indicadores rápidos
- Menu lateral fixo para navegação entre módulos
- Tabelas estruturadas para lançamento de notas e registro de presença
- Mural de avisos para comunicação entre escola, alunos e responsáveis

Essas decisões ajudam a tornar o sistema **mais organizado, intuitivo e eficiente para os usuários**.

### Design Centrado no Usuário (DCU)

O DCU é uma metodologia que coloca o usuário final no centro das decisões de design, considerando suas necessidades, limitações e comportamentos reais. 
No Escola360, esses princípios contribuíram para a redução de erros humanos, melhoria da usabilidade, redução da carga cognitiva e maior eficiência operacional com o objetivo de entregar não apenas código funcional, mas um sistema capaz de resolver problemas reais do ambiente educacional, proporcionando uma experiência digital mais eficiente e acessível. 

## Importância da Experiência do Usuário (UX)

A Experiência do Usuário é o conjunto de percepções, emoções e reações que uma pessoa tem ao interagir com um produto digital. Devemos sempre nos perguntar "como uma pessoa se sente ao usar esse sistema?".

Um sistema pode ter todas as informações que o usuário precisa e ainda assim falhar completamente. Isso acontece quando a interface é confusa, os botões estão no lugar errado, as cores dificultam a leitura ou o fluxo de navegação exige que o usuário adivinhe o próximo passo. E isso leva a desistência do usuário para usá-lo.

Um bom design de interface mostra que a pessoa está no controle, quando o usuário abre o aplicativo e imediatamente entende onde está, o que pode fazer e como chegar onde quer.

No contexto do Escola360, esse risco é especialmente crítico. O nosso usuário principal, que é o pai ou responsável, muitas vezes não tem familiaridade com tecnologia, acessa o aplicativo pelo celular em momentos rápidos do dia e precisa encontrar a informação que busca em segundos. Se a interface não for intuitiva, ele simplesmente para de usar e o problema que a plataforma veio resolver continua existindo.
 
No desenvolvimento do nosso projeto, a preocupação com o UX guiou decisões práticas desde o início: a escolha das cores com base na psicologia visual, a organização das informações mais importantes na tela inicial, a simplicidade dos ícones e a clareza das notificações. Cada uma dessas decisões tem um impacto direto em se um pai em Itapipoca vai abrir o aplicativo amanhã de manhã ou não.
 
E ainda mais importante, o UX tem que ser pensado no quesito de inclusão. Um design bem planejado torna a tecnologia acessível para quem mais precisa dela e é esse compromisso que orienta o desenvolvimento do Escola360.


### Protótipo de Alta Fidelidade (Figma)
 
Após a etapa de wireframe, o projeto Escola360 evoluiu para um protótipo de alta fidelidade, desenvolvido no Figma. Diferente do wireframe, que tem foco estrutural, o protótipo de alta fidelidade representa a interface de forma mais próxima ao produto final, incluindo identidade visual, paleta de cores, tipografia, componentes interativos, organização visual dos elementos, experiência de navegação, responsividade e usabilidade.
 
- [Protótipo no Figma](https://www.figma.com/site/Emqrc76z13FP6LB8lXMvCq/Escola360?node-id=0-1&t=YLUsID5bcvFmgdKQ-1)

---
 
## Arquitetura de Software
 
A arquitetura de software pode ser compreendida como a espinha dorsal que estrutura um sistema. Ela define não apenas seus componentes, mas também as relações entre eles e os princípios que governam sua evolução. Assim como um edifício precisa de um projeto estrutural, um sistema de software necessita de um planejamento arquitetônico para garantir seu funcionamento adequado e eficiente.
 
### Por que a Arquitetura é Importante?
 
A arquitetura permite a **modularização do sistema**, dividindo-o em partes colaborativas, o que possibilita o desenvolvimento paralelo entre equipes e reduz a sobrecarga cognitiva dos desenvolvedores. Ela também atua como um **artefato de comunicação** entre arquitetos, desenvolvedores, gerentes e clientes, alinhando expectativas e orientando decisões técnicas e de negócio.
 
Além disso, as decisões arquiteturais determinam, ainda antes da implementação, as tecnologias que poderão ser utilizadas, como ocorrerá o fluxo de dados entre os componentes e quais trade-offs serão aceitos, como o equilíbrio entre desempenho, escalabilidade e complexidade.
 

### Influência nos Atributos de Qualidade
 
Um dos aspectos mais relevantes da arquitetura é sua influência direta sobre os atributos de qualidade, que definem **como** o sistema se comporta:
 
| Atributo          | Impacto da Arquitetura                                                                                     |
|-------------------|------------------------------------------------------------------------------------------------------------|
| Escalabilidade    | A forma como o sistema é particionado determina sua capacidade de crescimento.                             |
| Segurança         | O isolamento de dados sensíveis e a definição de fronteiras de confiança reduzem a superfície de ataque.   |
| Desempenho        | O arranjo dos componentes e os fluxos de comunicação impactam diretamente a velocidade do sistema.         |
| Manutenibilidade  | Em um sistema bem projetado, alterações em uma regra de negócio não exigem modificações extensas em outros módulos. |
| Evolução          | Uma boa arquitetura protege as regras de negócio das mudanças tecnológicas, evitando reescritas completas. |
 
Concluindo, a qualidade de um projeto de software está diretamente relacionada à qualidade de sua arquitetura. É ela que determina se o software terá uma vida útil longa e sustentável ou então, se tornará um sistema legado de difícil manutenção. 

 - [Clique aqui para visualisar o projeto arquitetural do Escola360.](https://github.com/saviocunha/escola360/blob/main/Projeto_Arquitetural_Escola360.md)

---

## Visao Geral da Interface

O Escola360 é organizado em quatro perfis de acesso, cada um com sua própria
visão do sistema, sobre uma base comum de gestão de usuários, turmas,
disciplinas, notas e frequência.

### Funcionalidades implementadas

- Landing page de apresentacão com chamada para o sistema.
- Páginas institucionais: Sobre nós, Funcionalidades e Suporte.
- Tela de login com campos de e-mail e senha, opcão "Lembrar-me" e link de
  recuperação de senha
- Estrutura base do dashboard, preparada para receber os módulos por perfil
- Layout responsivo para celular, com menu hamburguer implementado apenas em CSS
- Identidade visual aplicada: paleta de cores, tipografia, logo e favicon.

### Funcionalidades previstas

- Autenticação real e controle de acesso por perfil
- Dashboards de gestor, professor, aluno e responsável
- Lançamento de notas e registro de frequência pela interface
- Boletim escolar e mural de avisos
- Geração de relatórios
- Integração entre a interface web e o banco de dados
 
 ---

 ## Interface Web Implementada (prints)

- Página Inicial
  
<img width="1253" height="626" alt="Captura de tela 2026-08-15 233729" src="https://github.com/user-attachments/assets/2563391e-7b75-4e21-bdf3-477b9f52caff" />

- Login

  <img width="1366" height="768" alt="Captura de tela 2026-08-15 233751" src="https://github.com/user-attachments/assets/7d29ebe3-c8d5-4ca5-8b58-495ef0886371" />

- Funcionalidades

  <img width="1366" height="768" alt="Captura de tela 2026-08-15 233906" src="https://github.com/user-attachments/assets/05180dc9-eabc-4cac-a2e8-e71883ad28c3" />


## Tecnologias Utilizadas

### Frontend (entrega desta Sprint)

| Tecnologia | Uso no projeto | Por que foi escolhida |
|---|---|---|
| **HTML** | Estrutura das seis paginas do site | Marcação semântica (`header`, `nav`, `main`, `section`, `article`, `footer`), que melhora acessibilidade e SEO |
| **CSS** | Toda a estilização, em um único `style.css` | Flexbox e media queries dão conta da responsividade sem dependências externas |
| **JavaScript** | Diretório reservado para as próximas etapas | O menu hamburguer foi resolvido apenas com CSS, então nenhum script foi necessário no MVP |
| **Google Fonts (DM Sans)** | Tipografia da interface | Fonte sem serifa de alta legibilidade em telas pequenas, ponto critico para o acesso via celular |

### Backend e dados

| Tecnologia | Uso no projeto | Por que foi escolhida |
|---|---|---|
| **Python 3.10+** | Modelagem do domínio em POO | Sintaxe legível e suporte nativo a herança, properties e encapsulamento |
| **PostgreSQL** | Projeto físico do banco de dados | Integridade referencial, constraints avançadas e conformidade com o padrão SQL |

### Ferramentas de desenvolvimento

| Ferramenta | Uso no projeto |
|---|---|
| **Git e GitHub** | Versionamento, hospedagem do código e colaboração entre os integrantes |
| **GitHub Pages** | Publicação do site, permitindo validar o resultado em celulares reais |
| **Visual Studio Code** | Editor padrão da equipe, com a extensão Live Server |
| **Figma** | Protótipo de alta fidelidade |
| **Canva** | Wireframe e sitemap |

## Processo de Desenvolvimento

### Divisão das tarefas

| Integrante | Responsabilidades |
|---|---|
| Francisco Savio | Home Page, arquitetura de pastas, relatórios |
| Beatriz Benigno | Página de Funcionalidades , identidade visual, menu hambúrguer responsivo, relatórios |
| Diogo Sousa | Tela de login completa (campos, botão, "Lembrar-me", recuperação de senha), correções de responsividade, relatórios |
| Junior Ferreira | Página "Sobre nós" e relatórios |

### Uso do GitHub e estratégia de versionamento

O código ficou centralizado em um repositório único, com todo o trabalho
integrado na branch `main`. Cada integrante trabalhava na sua frente e
sincronizava com `git pull` antes de enviar as alterações; as divergências
foram resolvidas por merge, sem perda de trabalho.

### Dificuldades encontradas e soluções adotadas

**Organização inicial dos arquivos.** Os primeiros arquivos foram criados
soltos na raiz do repositório. Conforme o número de páginas cresceu, ficou
claro que a navegação não escalaria, e a equipe reorganizou tudo nos
diretórios `css/`, `img/`, `js/` e `paginas/`, corrigindo todas as referências.

**Caminhos absolutos quebravam o site fora da raiz,** as páginas usavam
caminhos absolutos. De forma que, funcionava na máquina de quem escreveu, mas quebrava
imagens e estilos ao abrir o site de uma subpasta ou publicá-lo no GitHub
Pages. A solução foi converter todas as referências para caminhos relativos 
(usamos o cursor para resolver esse problema por nós, pois era apenas para substituir).

**Menu de navegação no celular.** O cabeçalho não cabia em telas pequenas e a
equipe ainda não havia estudado JavaScript. A solução foi implementar o menu
hamburguer apenas com CSS, usando um `checkbox` oculto controlado por um
`label` para guardar o estado de aberto e fechado, o que manteve o site sem
dependência de script.

**Volume do CSS.** Com um único arquivo de estilos passando de 600 linhas,
achar e alterar uma regra virou um gargalo. Foi separado os códigos para cada página e criado um glossário das propriedades usadas, que
serviu também como material de estudo para a equipe.

## O que é integração contínua e por que ela é importante para quem está aprendendo a programar?
A Integração Contínua (CI) é a prática de integrar o código de toda a equipe ao repositório principal com frequência, utilizando um sistema automatizado para verificar se tudo continua funcionando a cada mudança. 
Esse processo auxilia os desenvolvedores oferecendo um feedback rápido ao detectar erros logo após o envio do código. 
Dessa forma, fica muito mais fácil identificar a causa do problema e corrigi-lo imediatamente.

Entender e praticar a Integração Contínua traz vantagens cruciais para quem está aprendendo a programar, 
pois o aprendizado da programação vai além de memorizar a sintaxe de uma linguagem, envolvendo também hábitos de trabalho em equipe e entrega segura. 
Uma delas é a eliminação do medo de quebrar o sistema, já que a CI atua como uma rede de segurança onde qualquer engano é detectado pelos testes automatizados em poucos minutos, permitindo correções rápidas antes que a falha cause prejuízos, pois testa o programa em um ambiente totalmente limpo e padronizado, revelando arquivos esquecidos no computador ou diferenças entre sistemas operacionais

Para quem está aprendendo, criar o hábito de testar o código é de extrema importância. Essa prática transforma a forma de trabalhar (eliminando o medo de quebrar o sistema), aprimora a arquitetura do código e prepara o aluno para o mercado de trabalho, que valoriza profissionais familiarizados com esteiras de CI/CD.

Vale ressaltar que a equipe trabalhando com CI, tem mais facilidade para lançar novidades ou melhorias sem quebrar o sistema do usuário, como utilizar as Feature Flags: chaves de alternância no código que mantêm a nova funcionalidade "desligada" em produção até que esteja totalmente pronta e testada, sem precisar fazer um novo deploy.

É importante também não confundir a Integração Contínua com o conceito de Pipeline, que é a esteira completa de publicação. A Integração Contínua é a etapa focada em juntar o código e garantir que ele está funcionando através dos testes. 
Já o Pipeline é o caminho inteiro que o programa percorre: ele pega o código aprovado pela CI, faz checagens extras de segurança e instala o sistema automaticamente no servidor final para que os usuários possam usá-lo. 

**Exemplo prático de como a CI funciona no dia a dia:**

- Você escreve o código: Altera uma função no sistema e faz o push (envio) para o repositório no Git.

- A esteira entra em ação: O servidor de CI detecta a mudança, baixa o código em um ambiente limpo, compila a aplicação e roda os testes automatizados.

- Você recebe o resultado em minutos:

Se der certo (Verde): Seu código é integrado com segurança ao projeto principal.

Se der erro (Vermelho): A esteira te avisa imediatamente o local exato onde a alteração quebrou o sistema, permitindo que você corrija antes que outros desenvolvedores sejam afetados.

## Como um pipeline de CI funciona

Um Pipeline (ou esteira automatizada) é como se fosse uma linha de montagem de uma fábrica, só que para código de computador. É o caminho automático que o seu sistema faz desde a hora em que você termina de programar até o momento em que a novidade chega na tela do usuário.

Em vez de você ter que enviar os arquivos para o servidor na mão (o que é demorado e fácil de dar erro), a esteira faz tudo sozinha: ela junta o código, testa para ver se não quebrou nada, faz checagens de segurança e sobe para o sistema.

Se a esteira encontrar qualquer erro pelo caminho (como um teste que não passou), ela para na hora. Isso garante que nenhum código quebrado chegue até os clientes.

### As 4 Etapas do Pipeline

[ 1. Código (Git) ] ➔ [ 2. CI (Build e Teste) ] ➔ [ 3. Homologação ] ➔ [ 4. Produção ]

- Gatilho (Trigger): Você termina uma alteração e faz o envio (push) para o repositório no Git. A esteira detecta essa mudança e começa a rodar sozinha.
- Build: O servidor da esteira baixa o código e junta todas as peças do sistema em um ambiente limpo e neutro.
- Testes Automatizados: A esteira executa testes de código programados. Se algum teste falhar, ela cancela tudo e manda uma notificação de erro.
- Ambiente de Testes (Homologação / Staging): Se o código passar nos testes, a esteira instala a aplicação em um ambiente idêntico ao real, para que a equipe (ou ferramentas de checagem) possa ver o sistema funcionando na prática sem afetar os clientes reais.
- Publicação (Deploy em Produção): Após ser validada no ambiente de testes, a esteira publica a nova versão no servidor oficial de produção. O recurso fica disponível imediatamente para os usuários finais.

## Desenvolvedores

| Nome                              | E-mail                               |
|-----------------------------------|--------------------------------------|
| Aldemir Ferreira da Silva Junior  | junior.ferreira@aluno.ufca.edu.br    |
| Beatriz Benigno de Vasconcelos    | benigno.beatriz@aluno.ufca.edu.br    |
| Francisco Diogo de Sousa Silva    | sousa.diogo@aluno.ufca.edu.br        |
| Francisco Sávio Sousa da Cunha    | savio.cunha@aluno.ufca.edu.br        |
| João Paulo Lima David             | lima.david@aluno.ufca.edu.br         |

---

## Requisitos

- Python 3.12+
- Dependências gerenciadas pelo `uv` (ver `pyproject.toml` e `uv.lock`)

---

## Licença

Uso livre para fins acadêmicos e didáticos.
