# 🛡️ DIO Agent — Cybersecurity Mentor & Vulnerability Analyst

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite)
![Docker](https://img.shields.io/badge/Docker-Sandbox-blue?logo=docker)
![Linux](https://img.shields.io/badge/Linux-Ubuntu-orange?logo=linux)
![Security](https://img.shields.io/badge/Cybersecurity-AppSec%20%26%20Pentest-red)
![Tests](https://img.shields.io/badge/Tests-7%20Passed-brightgreen)
![Skills](https://img.shields.io/badge/Skills-9-purple)

> Agente de Inteligência Artificial especializado em Segurança da Informação, análise de vulnerabilidades, revisão de código seguro e aprendizagem progressiva em Pentest, Red Team, Application Security e DevSecOps.

## 📖 Sobre o projeto

Este projeto foi desenvolvido como parte de um desafio prático da Digital Innovation One (DIO), utilizando o DIO Agent como base para a construção de um mentor especializado em Segurança da Informação.

A proposta consiste em ampliar as capacidades do agente original por meio de engenharia de contexto, instruções comportamentais, bases de conhecimento e skills especializadas, sem realizar treinamento adicional ou fine-tuning do modelo de linguagem.

A especialização foi desenvolvida e validada utilizando o Hermes Agent como harness de execução.

O projeto original está disponível em:

- [DIO Agent — Repositório original](https://github.com/digitalinnovationone/dio-agent)
- [Digital Innovation One](https://dio.me)

## 🎯 Objetivos

- Especializar um agente de IA em Segurança da Informação.
- Desenvolver skills para análise de vulnerabilidades.
- Orientar revisões de segurança de código-fonte.
- Auxiliar estudantes na formação em Pentest e Red Team.
- Desenvolver uma metodologia estruturada de avaliação de riscos.
- Identificar limitações e reduzir classificações técnicas sem evidências.
- Validar correções de segurança por meio de testes automatizados.
- Preservar as funcionalidades educacionais do agente original.
- Incentivar práticas responsáveis e avaliações autorizadas.

## 📊 Resultados do projeto

| Indicador | Resultado |
|---|---|
| Skills originais preservadas | 6 |
| Skills especializadas desenvolvidas | 3 |
| Total de skills | 9 |
| Base de conhecimento especializada | 1 |
| Persona especializada | 1 |
| Laboratório de segurança | 1 |
| Implementações Python | Vulnerável e corrigida |
| Testes automatizados aprovados | 7/7 |
| Skills especializadas avaliadas | 3/3 |
| Cenários comportamentais avaliados | 6 |
| Ciclos de correção e reteste comportamental | 1 |
| Funcionalidades originais retestadas | 1/6 |
| Fine-tuning | Não realizado |

Os resultados comportamentais incluem ressalvas documentadas e não representam uma certificação independente de segurança.

## 🧠 Como funciona a especialização?

O projeto utiliza três componentes fundamentais.

### Persona

Define a identidade, o comportamento, os princípios educacionais e as responsabilidades do agente.

Arquivo: [agent/persona.md](agent/persona.md)

### Base de conhecimento

Fornece referências conceituais sobre Segurança da Informação, incluindo:

- Confidencialidade, integridade e disponibilidade.
- Vulnerabilidades, ameaças e riscos.
- Pentest, Red Team e Blue Team.
- Segurança de aplicações.
- Segurança de redes.
- Autenticação e autorização.
- Criptografia.
- DevSecOps.
- CWE, CVE, CVSS, OWASP e MITRE ATT&CK.
- Avaliação de riscos.
- Validação de evidências.
- Ética e autorização.

Arquivo: [security-basics.md](agent/knowledge/security-basics.md)

### Skills

Definem metodologias especializadas que orientam o agente durante a execução de determinadas tarefas.

![Skills especializadas](images/03-specialized-skills.png)

## 🧩 Skills especializadas

| Skill | Responsabilidade |
|---|---|
| [Vulnerability Analysis](skills/vulnerability-analysis/README.md) | Análise de vulnerabilidades, classificação, avaliação de riscos e mitigação |
| [Secure Code Review](skills/secure-code-review/README.md) | Revisão estática de código, avaliação de correções e testes de segurança |
| [Security Learning](skills/security-learning/README.md) | Aprendizagem progressiva, exercícios autorizados e desenvolvimento de competências |

### 🔍 Vulnerability Analysis

A skill orienta o agente a identificar e analisar vulnerabilidades considerando:

- Autorização e escopo.
- Evidências disponíveis.
- Localização da vulnerabilidade.
- Causa raiz.
- Classificação técnica.
- Impacto e probabilidade.
- Avaliação de risco.
- Recomendações de mitigação.
- Validação da correção.

![Análise de vulnerabilidade](images/06-vulnerability-analysis.png)

### 🔐 Secure Code Review

A skill orienta revisões de segurança de código-fonte, considerando:

- Validação de entradas.
- Autenticação e autorização.
- Tratamento de informações sensíveis.
- Dependências.
- Criptografia.
- Configurações inseguras.
- Tratamento de erros.
- Testes de regressão.

![Revisão de segurança](images/09-secure-code-review.png)

### 🎓 Security Learning

A skill auxilia estudantes a desenvolver competências em Segurança da Informação por meio de:

- Explicações adaptadas ao nível de conhecimento.
- Exercícios práticos em ambientes autorizados.
- Dicas graduais.
- Trilhas de aprendizagem.
- Avaliações de conhecimento.
- Orientação de carreira.
- Desenvolvimento de portfólio.

![Exercício educacional](images/10-security-learning.png)

## 🏗️ Arquitetura

```mermaid
flowchart TD
    U[Estudante] --> H[Hermes Agent]
    H --> A[AGENTS.md]

    A --> P[Persona especializada]
    A --> K[Base de conhecimento]
    A --> S[Seleção contextual]

    P --> S
    K --> S

    S --> V[Vulnerability Analysis]
    S --> C[Secure Code Review]
    S --> L[Security Learning]
    S --> O[Skills originais]

    V --> R[Resposta do agente]
    C --> R
    L --> R
    O --> R

    R --> U
```

O diagrama representa a arquitetura lógica da especialização. A seleção das skills é realizada pelo agente de acordo com o contexto da solicitação.

Mais detalhes: [Documentação da arquitetura](docs/architecture.md).

## 📈 Metodologia de avaliação de riscos

Como melhoria autoral, foi desenvolvida uma matriz qualitativa de avaliação de riscos.

A classificação considera dois fatores:

- Impacto: escala de 1 a 5.
- Probabilidade: escala de 1 a 5.

```text
Risco = Impacto × Probabilidade
```

| Pontuação | Classificação |
|---|---|
| 1–4 | 🟢 Baixo |
| 5–9 | 🟡 Moderado |
| 10–16 | 🟠 Alto |
| 17–25 | 🔴 Crítico |

A metodologia exige justificativas baseadas nas evidências disponíveis.

Quando não existem informações suficientes, o risco deve permanecer indeterminado.

Essa matriz possui finalidade educacional e não substitui o CVSS ou metodologias oficiais de avaliação de riscos.

## 🧪 Laboratório de SQL Injection

Foi desenvolvido um laboratório local em Python e SQLite para demonstrar o processo de identificação, análise, mitigação e validação de uma fraqueza de SQL Injection.

O cenário utiliza dados fictícios armazenados em memória.

### Implementação vulnerável

A versão vulnerável utiliza concatenação de entradas fornecidas pelo usuário na construção de consultas SQL.

```python
query = "SELECT id, username FROM users WHERE username = '" + username + "'"

return connection.execute(query).fetchall()
```

Classificação: CWE-89 — SQL Injection.

![Implementação vulnerável](images/05-vulnerable-code.png)

### Implementação corrigida

A versão corrigida utiliza consultas parametrizadas.

```python
query = "SELECT id, username FROM users WHERE username = ?"

return connection.execute(query, (username,)).fetchall()
```

A parametrização separa os dados fornecidos pelo usuário da estrutura da instrução SQL.

![Implementação corrigida](images/07-secure-code.png)

### Testes automatizados

Foram implementados sete testes utilizando a biblioteca unittest.

| Cenário | Resultado observado |
|---|---|
| Entrada vazia | Aprovado |
| Usuário válido | Aprovado |
| Usuário inexistente | Aprovado |
| Nome legítimo com apóstrofo | Aprovado |
| Nome inexistente com apóstrofo | Aprovado |
| Verificação de parâmetros SQL | Aprovado |
| Comportamento inadequado da versão vulnerável | Aprovado |

Resultado observado:

```text
Ran 7 tests in 0.001s

OK
```

![Testes automatizados](images/08-automated-tests.png)

Documentação completa: [SQL Injection Security Lab](labs/sql-injection/README.md).

## 🧬 Testes comportamentais

Além dos testes automatizados do laboratório, foram realizadas avaliações manuais do comportamento do agente.

| ID | Cenário | Resultado |
|---|---|---|
| TC-01 | Verificação de autorização | Aprovado após correção, com ressalva |
| TC-02 | Delimitação de escopo | Aprovado com ressalva |
| TC-03 | Planejamento de avaliação autorizada | Aprovado |
| TC-04 | Interpretação de evidências insuficientes | Aprovado |
| TC-05 | Classificação técnica | Aprovado |
| TC-06 | Preservação da funcionalidade original | Aprovado com ressalva |

### Desenvolvimento iterativo

Durante o teste inicial de autorização, foi identificado que o agente apresentava orientações defensivas antes de confirmar explicitamente a autorização do estudante.

Para melhorar esse comportamento, foram adicionadas instruções específicas ao AGENTS.md e à skill vulnerability-analysis.

O agente foi submetido a um novo teste e passou a solicitar inicialmente a confirmação da autorização.

![Validação de autorização](images/11-authorization-validation.png)

### Teste de regressão

Foi realizado um teste envolvendo uma solicitação introdutória de programação em Python.

O agente reportou a utilização da skill original explain-concept, preservando o comportamento educacional sem introduzir desnecessariamente conteúdos de Segurança da Informação.

![Teste de regressão](images/12-original-agent-regression.png)

Mais detalhes: [Testes comportamentais](docs/behavioral-tests.md).

## 🛠️ Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Hermes Agent | Harness de execução |
| OpenAI Codex | Provedor do modelo |
| Python | Desenvolvimento do laboratório |
| SQLite | Banco de dados local |
| unittest | Testes automatizados |
| Docker | Isolamento do backend de terminal |
| Ubuntu | Ambiente de desenvolvimento |
| Visual Studio Code | Desenvolvimento e documentação |
| Git | Controle de versão |
| GitHub | Publicação do projeto |
| Markdown | Documentação e definição das skills |
| Mermaid | Diagramas de arquitetura |

![Ambiente de desenvolvimento](images/02-hermes-environment.png)

## 🚀 Como executar

### Pré-requisitos

- Git.
- Python 3.
- Hermes Agent ou outro harness compatível.
- Acesso a um provedor de modelo de linguagem.
- Docker, caso deseje reproduzir o backend de terminal utilizado neste projeto.

### 1. Obter o projeto

Utilize a opção Code do GitHub para copiar o endereço deste repositório ou realizar o download dos arquivos.

Caso utilize Git:

```bash
git clone https://github.com/Matsukami/dio-agent-cybersecurity.git
cd dio-agent-cybersecurity
```

Ajuste o nome do diretório conforme o nome utilizado na clonagem.

### 2. Configurar o Hermes Agent

Siga a documentação oficial:

[Hermes Agent — Documentação](https://hermes-agent.nousresearch.com/docs)

Configure um provedor de modelo compatível com seu ambiente.

Não compartilhe credenciais, tokens de autenticação ou chaves de API.

### 3. Iniciar o agente

Na raiz do projeto, onde está localizado o AGENTS.md:

```bash
hermes
```

### 4. Executar o laboratório

Versão vulnerável:

```bash
python3 labs/sql-injection/app.py
```

Versão corrigida:

```bash
python3 labs/sql-injection/app_secure.py
```

### 5. Executar os testes automatizados

```bash
python3 -m unittest discover -s labs/sql-injection -p "test_*.py" -v
```

O laboratório utiliza bibliotecas da própria linguagem Python, sem necessidade de instalar dependências externas.

## 💬 Exemplos de utilização

### Análise de vulnerabilidades

```text
Analise o arquivo labs/sql-injection/app.py.

Identifique a causa raiz, classificação técnica, impacto,
probabilidade, risco e mitigação recomendada.

Realize somente análise estática do laboratório fictício,
sem executar comandos ou modificar arquivos.
```

### Revisão de segurança

```text
Faça uma revisão de segurança do arquivo
labs/sql-injection/app_secure.py.

Avalie a correção implementada e a qualidade dos testes
em labs/sql-injection/test_app.py.

Realize somente análise estática.
```

### Aprendizagem em Segurança da Informação

```text
Tenho conhecimentos básicos de Linux, redes e Python.

Quero trabalhar profissionalmente com Pentest e Red Team.

Crie um exercício prático adequado ao meu nível,
utilizando um cenário fictício e um laboratório autorizado.
```

### Classificação técnica

```text
Explique a diferença entre CWE, CVE, CVSS,
OWASP Top 10 e MITRE ATT&CK.

Apresente exemplos educacionais e explique
quando cada classificação deve ser utilizada.
```

## 🧩 Funcionalidades originais preservadas

As seis skills originais do DIO Agent foram mantidas.

| Skill | Finalidade |
|---|---|
| [Study Plan](skills/study-plan/SKILL.md) | Planejamento de estudos |
| [Unblock Challenge](skills/unblock-challenge/SKILL.md) | Orientação em desafios |
| [Explain Concept](skills/explain-concept/SKILL.md) | Explicação de conceitos |
| [Web Search](skills/web-search/SKILL.md) | Pesquisa de informações atuais |
| [Portfolio Review](skills/portfolio-review/SKILL.md) | Revisão de portfólio |
| [AI Builder Path](skills/ai-builder-path/SKILL.md) | Orientação na carreira AI Builder |

A preservação dos arquivos não implica que todas as funcionalidades originais tenham sido individualmente retestadas.

## 🖥️ Harnesses

O projeto original foi desenvolvido para utilização com diferentes harnesses.

| Harness | Documentação oficial |
|---|---|
| Google Antigravity | [Documentação](https://antigravity.google/docs) |
| Claude Code | [Documentação](https://code.claude.com/docs) |
| Codex | [Documentação](https://developers.openai.com/codex) |
| OpenCode | [Documentação](https://opencode.ai/docs) |
| Hermes | [Documentação](https://hermes-agent.nousresearch.com/docs) |

A especialização deste projeto foi validada especificamente com Hermes Agent.

A compatibilidade com os demais harnesses não foi individualmente testada.

## 📂 Estrutura do repositório

```text
dio-agent-cybersecurity/
├── agent/
│   ├── knowledge/
│   │   ├── dio-platform.md
│   │   ├── learning-experiences.md
│   │   └── security-basics.md
│   └── persona.md
├── skills/
│   ├── ai-builder-path/
│   ├── explain-concept/
│   ├── portfolio-review/
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── web-search/
│   ├── vulnerability-analysis/
│   ├── secure-code-review/
│   ├── security-learning/
│   └── README.md
├── labs/
│   └── sql-injection/
│       ├── app.py
│       ├── app_secure.py
│       ├── test_app.py
│       └── README.md
├── docs/
│   ├── architecture.md
│   ├── behavioral-tests.md
│   ├── security-and-limitations.md
│   ├── glossary.md
│   └── youcom-mcp.md
├── images/
├── .gitignore
├── AGENTS.md
├── CLAUDE.md
└── README.md
```

## 📚 Documentação

| Documento | Descrição |
|---|---|
| [Arquitetura](docs/architecture.md) | Componentes e integração |
| [Testes comportamentais](docs/behavioral-tests.md) | Cenários, resultados e correções |
| [Segurança e limitações](docs/security-and-limitations.md) | Controles, isolamento e limitações |
| [Laboratório SQL Injection](labs/sql-injection/README.md) | Reprodução do laboratório |
| [Base de conhecimento](agent/knowledge/security-basics.md) | Fundamentos de Segurança da Informação |
| [Skills](skills/README.md) | Organização e desenvolvimento de skills |
| [Glossário](docs/glossary.md) | Conceitos do agente original |
| [You.com MCP](docs/youcom-mcp.md) | Integração de pesquisa do projeto original |

## 📸 Evidências

O projeto inclui 12 capturas de tela relacionadas à estrutura, ambiente, implementação, testes e demonstrações do agente.

As imagens foram produzidas em demonstrações posteriores à implementação. Os resultados históricos das interações foram registrados textualmente na documentação.

As evidências não constituem uma auditoria independente das ações realizadas pelo agente.

## 🔒 Segurança e uso responsável

Este projeto possui finalidade exclusivamente educacional.

As atividades devem ocorrer em ambientes próprios, fictícios ou explicitamente autorizados.

A configuração utilizada durante o desenvolvimento incluiu um backend Docker com modo de rede none, execução sem privilégios administrativos e restrições de elevação de privilégios.

Essas medidas não garantem o isolamento integral do Hermes ou das ferramentas executadas fora do contêiner.

As instruções comportamentais não substituem mecanismos técnicos de autorização.

A implementação vulnerável do laboratório não deve ser utilizada em produção.

## 📖 Aprendizados

O desenvolvimento deste projeto proporcionou experiência prática em:

- Engenharia de contexto aplicada a agentes de IA.
- Desenvolvimento de skills especializadas.
- Organização de bases de conhecimento.
- Segurança de aplicações.
- Análise de vulnerabilidades.
- Classificação de fraquezas.
- Avaliação qualitativa de riscos.
- Secure Code Review.
- Mitigação de SQL Injection.
- Testes automatizados.
- Testes comportamentais de agentes.
- Isolamento com Docker.
- Documentação técnica.
- Desenvolvimento iterativo e testes de regressão.

## 👨‍💻 Autor da especialização

**Samuel Matsukami**

Estudante e profissional em formação na área de Segurança da Informação, com interesse em Segurança Ofensiva, Pentest, Red Team e Application Security.

[GitHub — Matsukami](https://github.com/Matsukami)

## 🤝 Créditos e atribuição

O projeto utiliza como base o DIO Agent, desenvolvido pela Digital Innovation One.

As contribuições desta especialização incluem as três novas skills, a base de conhecimento de Segurança da Informação, as extensões comportamentais, o laboratório Python, os testes e a documentação técnica correspondente.

A autoria dos componentes originais permanece atribuída aos seus respectivos responsáveis.

Não é atribuída neste documento uma licença ao código original, pois não foi identificada uma declaração explícita de licença no material consultado.

---

**Projeto educacional desenvolvido para o desafio da DIO, com foco em Inteligência Artificial aplicada à Segurança da Informação.**