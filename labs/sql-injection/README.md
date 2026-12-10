# SQL Injection Security Lab

## Objetivo

Demonstrar a identificação, análise e correção de uma fraqueza de SQL Injection em uma aplicação Python fictícia.

O laboratório também permite validar a utilização das skills vulnerability-analysis e secure-code-review.

## Tecnologias

- Python 3
- SQLite
- unittest
- Hermes Agent

Não são necessárias bibliotecas Python externas para executar o laboratório.

## Estrutura

```text
sql-injection/
├── app.py
├── app_secure.py
├── test_app.py
└── README.md
```

| Arquivo | Finalidade |
|---|---|
| app.py | Implementação intencionalmente vulnerável |
| app_secure.py | Implementação corrigida |
| test_app.py | Testes automatizados |
| README.md | Documentação do laboratório |

## Cenário

O laboratório simula uma consulta de usuários em um banco de dados fictício SQLite.

Os registros são armazenados em memória e descartados ao encerrar a aplicação.

O cenário adapta o exercício original de autenticação para uma consulta educacional de usuários, sem utilizar senhas reais ou serviços externos.

## Implementação vulnerável

A versão original constrói uma instrução SQL por concatenação de uma entrada fornecida pelo usuário.

```python
query = "SELECT id, username FROM users WHERE username = '" + username + "'"

return connection.execute(query).fetchall()
```

Essa construção permite que caracteres presentes na entrada interfiram na estrutura da instrução SQL.

Classificação: CWE-89 — SQL Injection.

![Código vulnerável](../../images/05-vulnerable-code.png)

## Implementação corrigida

A correção utiliza uma consulta parametrizada.

```python
query = "SELECT id, username FROM users WHERE username = ?"

return connection.execute(query, (username,)).fetchall()
```

A parametrização mantém os valores fornecidos pelo usuário separados da estrutura da consulta.

![Código corrigido](../../images/07-secure-code.png)

## Execução

A partir da raiz do repositório:

### Versão vulnerável

```bash
python3 labs/sql-injection/app.py
```

### Versão corrigida

```bash
python3 labs/sql-injection/app_secure.py
```

Utilize exclusivamente os dados fictícios do laboratório.

Exemplos de usuários disponíveis:

- admin_demo
- student_demo
- guest_demo

## Testes automatizados

Execute:

```bash
python3 -m unittest discover -s labs/sql-injection -p "test_*.py" -v
```

### Casos de teste

| Teste | Resultado observado |
|---|---|
| Entrada vazia | Aprovado |
| Nome inexistente com apóstrofo | Aprovado |
| Usuário inexistente | Aprovado |
| Utilização de parâmetros SQL | Aprovado |
| Nome legítimo com apóstrofo | Aprovado |
| Usuário válido | Aprovado |
| Comportamento inadequado da versão vulnerável | Aprovado |

### Resultado observado

```text
Ran 7 tests in 0.001s

OK
```

![Testes automatizados](../../images/08-automated-tests.png)

O tempo de execução pode variar conforme o ambiente.

## Análise com Hermes Agent

O laboratório pode ser utilizado para solicitar uma análise estática da implementação vulnerável e uma revisão da implementação corrigida.

As análises devem considerar causa raiz, classificação técnica, evidências, mitigação e testes de regressão.

![Análise de vulnerabilidade](../../images/06-vulnerability-analysis.png)

![Revisão de código seguro](../../images/09-secure-code-review.png)

## Limitações

Os testes não representam uma auditoria completa de segurança.

O laboratório não implementa um sistema real de autenticação ou autorização.

A versão vulnerável permanece disponível exclusivamente para comparação educacional.

Não utilize a implementação vulnerável em produção.

## Conclusão

O laboratório demonstra o ciclo de identificação de uma fraqueza, análise da causa raiz, implementação da mitigação e validação por testes automatizados.

A utilização de consultas parametrizadas corrige a construção insegura no caminho de consulta analisado.