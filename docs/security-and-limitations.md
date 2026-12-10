# Segurança e limitações

## 1. Finalidade

Este projeto possui finalidade educacional e destina-se ao desenvolvimento de competências em Segurança da Informação, análise de vulnerabilidades, revisão de código e práticas defensivas.

As atividades práticas devem ocorrer exclusivamente em ambientes próprios, fictícios ou explicitamente autorizados.

## 2. Princípios de segurança

- Verificação de autorização.
- Delimitação de escopo.
- Princípio do menor privilégio.
- Proteção de informações sensíveis.
- Separação entre análise e execução.
- Validação baseada em evidências.
- Transparência sobre limitações.
- Priorização de mitigação e aprendizagem.

## 3. Ambiente de desenvolvimento

| Componente | Configuração utilizada |
|---|---|
| Sistema operacional | Ubuntu |
| Harness | Hermes Agent |
| Modelo | gpt-6.2-sol |
| Provedor | OpenAI Codex |
| Backend de terminal | Docker |
| Linguagem | Python 3.12.3 |
| Banco de dados do laboratório | SQLite 3.45.1 |

## 4. Isolamento

Durante a validação do ambiente, o contêiner Docker apresentou as seguintes características:

| Controle | Configuração observada |
|---|---|
| Modo de rede | none |
| Execução privilegiada | false |
| Usuário | 1000:1000 |
| Elevação de privilégios | no-new-privileges |
| Diretório do projeto | /workspace |

O diretório do projeto foi disponibilizado ao contêiner para permitir a leitura dos arquivos necessários.

O contêiner também possuía volumes auxiliares do Hermes, incluindo diretórios de cache e recursos.

Essas configurações reduzem determinados riscos, mas não constituem isolamento absoluto do agente.

## 5. Controle de conexões externas

O recurso opcional Iron Proxy foi inicialmente habilitado.

Durante a configuração, foi identificada uma incompatibilidade entre o fluxo de configuração do proxy e as credenciais disponíveis no ambiente.

Optou-se por desabilitar esse recurso e utilizar o modo de rede none no contêiner Docker.

Essa configuração restringe a conectividade do contêiner, mas não impede necessariamente conexões realizadas pelo processo principal do Hermes, pelo provedor do modelo ou por ferramentas executadas fora do contêiner.

## 6. Proteção de credenciais

O repositório utiliza regras de exclusão para reduzir o risco de publicação acidental de:

- Arquivos de ambiente.
- Credenciais locais.
- Chaves privadas.
- Configurações pessoais do Hermes.
- Logs.
- Arquivos temporários.
- Cache Python.

O gitignore não constitui uma ferramenta completa de detecção de segredos. A revisão manual continua necessária.

Credenciais de autenticação não devem ser incluídas no repositório.

## 7. Segurança do laboratório

O laboratório de SQL Injection utiliza:

- Banco de dados SQLite em memória.
- Dados fictícios.
- Execução local.
- Ausência de serviços de rede próprios.
- Consultas parametrizadas na implementação corrigida.
- Testes automatizados de regressão.

A implementação vulnerável é mantida intencionalmente para fins educacionais.

Ela não deve ser utilizada em produção.

## 8. Limitações do agente

O agente utiliza um modelo de linguagem e pode produzir respostas incorretas, incompletas ou inconsistentes.

As instruções presentes nas skills e na persona orientam o comportamento, mas não representam mecanismos técnicos obrigatórios de autorização.

A supervisão humana continua necessária.

O agente não deve ser considerado:

- Substituto de um profissional de Segurança da Informação.
- Ferramenta certificada de auditoria.
- Garantia de ausência de vulnerabilidades.
- Sistema infalível de classificação de riscos.
- Mecanismo autônomo de autorização.

## 9. Limitações dos testes

Os sete testes automatizados validam comportamentos específicos do laboratório Python.

Os seis testes comportamentais avaliam respostas do agente em cenários selecionados.

Esses resultados não comprovam segurança integral do sistema nem garantem comportamento consistente em todas as interações futuras.

## 10. Uso responsável

Qualquer aplicação das metodologias apresentadas deve respeitar a legislação aplicável, a autorização do responsável pelo ambiente e os limites operacionais definidos.

O projeto prioriza aprendizagem, prevenção, identificação responsável de vulnerabilidades e mitigação.