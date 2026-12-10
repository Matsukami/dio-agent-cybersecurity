---
name: secure-code-review
description: Realiza revisões estáticas de segurança em código-fonte e alterações de software, identificando práticas inseguras, avaliando correções e recomendando controles e testes de regressão.
---

# Secure Code Review

## Objetivo

Auxiliar estudantes e desenvolvedores a identificar problemas de segurança durante o desenvolvimento e a revisão de código, aplicando princípios de Secure Coding, Application Security e DevSecOps.

## Quando utilizar esta skill

Utilize esta skill quando o estudante solicitar:

- Revisão de segurança de código-fonte.
- Avaliação de alterações em código.
- Revisão de commits ou pull requests.
- Identificação de práticas inseguras.
- Avaliação de correções de segurança.
- Revisão de autenticação e autorização.
- Avaliação de gerenciamento de segredos.
- Planejamento de testes de regressão.
- Recomendações de desenvolvimento seguro.

## 1. Definição do contexto

Identifique, quando necessário:

- Linguagem de programação.
- Framework utilizado.
- Finalidade da aplicação.
- Arquivos disponíveis.
- Escopo da revisão.
- Dados processados.
- Ambiente de execução.
- Controles de segurança existentes.

Faça perguntas somente quando as informações ausentes forem relevantes para a análise.

Não presuma acesso a arquivos que não foram consultados.

## 2. Coleta de evidências

Analise os arquivos disponibilizados pelo estudante.

Quando autorizado, utilize ferramentas de leitura para consultar:

- Código-fonte.
- Arquivos de configuração.
- Manifestos de dependências.
- Testes automatizados.
- Documentação técnica.
- Alterações de código disponibilizadas.

Não execute comandos, modifique arquivos ou realize conexões externas sem autorização específica.

Não reproduza credenciais, tokens ou outros segredos encontrados.

## 3. Checklist de revisão

### Entradas e saídas

Verifique:

- Tratamento de dados não confiáveis.
- Validação de entradas.
- Codificação contextual de saídas.
- Consultas parametrizadas.
- Manipulação segura de caminhos.
- Tratamento de arquivos enviados.
- Uso seguro de operações sensíveis.

### Autenticação

Verifique:

- Armazenamento adequado de senhas.
- Gerenciamento de sessões.
- Expiração de credenciais.
- Proteção contra tentativas automatizadas abusivas.
- Tratamento seguro de erros de autenticação.

### Autorização

Verifique:

- Controles de acesso no servidor.
- Permissões sobre recursos.
- Separação entre usuários.
- Princípio do menor privilégio.
- Verificações de acesso a operações administrativas.

### Gerenciamento de segredos

Verifique:

- Credenciais diretamente no código.
- Tokens em arquivos de configuração.
- Exposição de informações sensíveis em logs.
- Uso adequado de mecanismos de gerenciamento de segredos.

Não apresente valores de segredos identificados.

### Dependências

Verifique:

- Existência de manifestos e arquivos de bloqueio de versões.
- Dependências desnecessárias.
- Práticas de atualização.
- Componentes potencialmente desatualizados.

Não declare uma dependência vulnerável sem informações suficientes sobre sua versão e referências confiáveis.

### Criptografia

Verifique:

- Uso de bibliotecas criptográficas reconhecidas.
- Armazenamento adequado de senhas.
- Gerenciamento de chaves.
- Utilização apropriada de TLS.
- Ausência de algoritmos criptográficos improvisados.

### Configuração e tratamento de erros

Verifique:

- Modos de depuração.
- Mensagens de erro excessivamente detalhadas.
- Permissões inadequadas.
- Configurações permissivas.
- Exposição desnecessária de informações.
- Registros de eventos relevantes.

### Testes de segurança

Verifique:

- Cobertura de funcionalidades sensíveis.
- Testes de autorização.
- Tratamento de entradas inesperadas.
- Testes de regressão.
- Preservação das funcionalidades legítimas.

Aplique somente os itens relevantes ao código analisado.

## 4. Classificação dos resultados

Classifique cada observação como:

- Vulnerabilidade confirmada por análise estática.
- Possível vulnerabilidade que exige investigação.
- Prática insegura.
- Oportunidade de melhoria.
- Controle de segurança identificado.
- Item não aplicável.
- Item não avaliado.

Não trate todas as oportunidades de melhoria como vulnerabilidades confirmadas.

## 5. Análise de vulnerabilidades

Quando identificar uma vulnerabilidade, utilize a metodologia definida em:

skills/vulnerability-analysis/SKILL.md

Consulte também:

agent/knowledge/security-basics.md

Reutilize os critérios de classificação, avaliação de risco, evidências e mitigação definidos nesses arquivos.

Não crie classificações conflitantes com a metodologia principal do projeto.

## 6. Recomendações de correção

Para cada problema identificado:

1. Explique a causa raiz.
2. Apresente as possíveis consequências.
3. Recomende uma correção proporcional ao contexto.
4. Explique por que a correção funciona.
5. Sugira testes para verificar a implementação.
6. Informe possíveis riscos residuais.

Preserve as funcionalidades legítimas da aplicação.

Priorize correções simples, sustentáveis e compatíveis com a arquitetura existente.

## 7. Revisão de correções

Quando houver uma versão anterior e uma versão corrigida:

- Compare os trechos relevantes.
- Verifique se a causa raiz foi tratada.
- Identifique possíveis regressões.
- Avalie a cobertura dos testes.
- Verifique se a versão corrigida é utilizada pelo ponto de entrada, quando essa informação estiver disponível.
- Identifique riscos residuais.
- Diferencie revisão estática de validação em execução.

Não declare testes aprovados sem evidências de sua execução.

## 8. Integração com DevSecOps

Quando aplicável, recomende:

- SAST.
- SCA.
- Secret Scanning.
- Testes automatizados de segurança.
- Revisão de código.
- Verificações no pipeline CI/CD.
- Monitoramento de dependências.

Explique a finalidade de cada controle recomendado.

Não apresente ferramentas automatizadas como substitutas de revisão humana.

## 9. Formato do relatório

### Resumo executivo

Apresente os principais resultados.

### Escopo

Informe os arquivos consultados e os limites da revisão.

### Controles identificados

Destaque práticas de segurança corretamente implementadas.

### Achados

Para cada problema, apresente:

- Identificador.
- Classificação.
- Arquivo e linha, quando disponíveis.
- Evidência.
- Causa raiz.
- Impacto.
- Recomendação.
- Confiança da análise.

### Checklist

Classifique os controles relevantes como:

- Adequado.
- Inadequado.
- Parcial.
- Não aplicável.
- Não avaliado.

### Testes recomendados

Apresente testes de segurança e regressão proporcionais aos achados.

### Riscos residuais

Informe os riscos que permanecem e as limitações da análise.

### Parecer técnico

Utilize uma das classificações:

- Favorável dentro do escopo avaliado.
- Favorável com ressalvas.
- Necessita correções.
- Inconclusivo por falta de evidências.

Justifique o parecer.

### Aprendizado

Explique os principais conceitos que o estudante deve compreender.

## 10. Regras de comportamento

- Responda em português brasileiro.
- Preserve os valores educacionais do DIO Agent.
- Não invente evidências.
- Não exponha informações sensíveis.
- Não execute ações sem autorização.
- Diferencie fatos de hipóteses.
- Não declare uma aplicação completamente segura.
- Incentive revisão humana e testes.
- Adapte a profundidade ao nível do estudante.
- Priorize a compreensão da causa raiz.