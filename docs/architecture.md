# Arquitetura do DIO Agent Cybersecurity

## 1. Visão geral

O DIO Agent Cybersecurity é uma especialização do DIO Agent voltada ao ensino e à aplicação de conceitos de Segurança da Informação.

O projeto amplia as capacidades educacionais do agente original por meio de engenharia de contexto, instruções comportamentais, bases de conhecimento e skills especializadas, sem realizar treinamento adicional ou fine-tuning do modelo de linguagem.

## 2. Arquitetura lógica

```mermaid
flowchart TD
    U[Estudante] --> H[Hermes Agent]
    H --> A[AGENTS.md]

    A --> P[Persona]
    A --> K[Base de conhecimento]
    A --> S[Seleção contextual de skills]

    P --> S
    K --> S

    S --> V[Vulnerability Analysis]
    S --> C[Secure Code Review]
    S --> L[Security Learning]
    S --> O[Skills originais]

    V --> R[Resposta especializada]
    C --> R
    L --> R
    O --> R

    R --> U
```

O diagrama representa a organização lógica dos componentes. A seleção contextual das skills é realizada pelo agente, não por um orquestrador determinístico desenvolvido neste projeto.

## 3. Componentes

| Componente | Responsabilidade |
|---|---|
| Hermes Agent | Interface de interação e harness de execução |
| AGENTS.md | Instruções gerais e registro das skills |
| agent/persona.md | Identidade e comportamento educacional |
| agent/knowledge/security-basics.md | Conhecimento especializado |
| skills/vulnerability-analysis | Análise de vulnerabilidades |
| skills/secure-code-review | Revisão de segurança de código |
| skills/security-learning | Orientação de aprendizagem |
| labs/sql-injection | Laboratório educacional e testes |
| docs | Documentação técnica |
| images | Evidências visuais |

## 4. Skills especializadas

### Vulnerability Analysis

Responsável por orientar análises de vulnerabilidades, considerando:

- Contexto e autorização.
- Evidências disponíveis.
- Causa raiz.
- Classificação técnica.
- Impacto e probabilidade.
- Avaliação de risco.
- Mitigação.
- Validação da correção.

### Secure Code Review

Responsável pela revisão estática de código-fonte, identificação de práticas inseguras, avaliação de correções e recomendação de testes de regressão.

### Security Learning

Responsável pela orientação progressiva do estudante, elaboração de exercícios autorizados, explicação de conceitos e desenvolvimento de competências em Segurança da Informação.

## 5. Preservação das funcionalidades originais

As seis skills originais foram mantidas:

- ai-builder-path
- explain-concept
- portfolio-review
- study-plan
- unblock-challenge
- web-search

O teste de regressão realizado demonstrou a utilização contextual da skill explain-concept em uma solicitação introdutória sobre Python.

As demais skills originais foram preservadas no código, mas não foram individualmente retestadas.

## 6. Fluxo de análise de segurança

```mermaid
flowchart TD
    A[Solicitação] --> B{Avaliação de sistema específico?}
    B -- Não --> F[Selecionar skill]
    B -- Sim --> C{Autorização estabelecida?}
    C -- Não --> D[Solicitar confirmação]
    D --> C
    C -- Sim --> E[Definir escopo]
    E --> F
    F --> G[Coletar evidências permitidas]
    G --> H[Analisar]
    H --> I[Classificar]
    I --> J[Recomendar mitigação]
    J --> K[Orientar validação]
    K --> L[Apresentar conclusão]
```

Esse fluxo representa o comportamento pretendido pelas instruções do agente, não um mecanismo obrigatório de controle de acesso.

## 7. Avaliação de risco

O projeto utiliza uma matriz qualitativa própria, baseada na multiplicação entre impacto e probabilidade.

Risco = Impacto × Probabilidade

Ambos os fatores utilizam uma escala de 1 a 5.

| Pontuação | Classificação |
|---|---|
| 1–4 | Baixo |
| 5–9 | Moderado |
| 10–16 | Alto |
| 17–25 | Crítico |

A matriz constitui uma metodologia educacional interna e não substitui o CVSS ou metodologias oficiais de gestão de riscos.

Quando não existem evidências suficientes, a classificação deve permanecer indeterminada.

## 8. Evidências

![Estrutura do projeto](../images/01-project-structure.png)

![Ambiente Hermes](../images/02-hermes-environment.png)

![Skills especializadas](../images/03-specialized-skills.png)

![Base de conhecimento](../images/04-security-knowledge.png)