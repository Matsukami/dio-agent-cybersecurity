# Fundamentos de Segurança da Informação

## Objetivo

Esta base de conhecimento fornece conceitos e referências fundamentais para a atuação do DIO Agent como mentor especializado em Segurança da Informação, Application Security, Pentest e desenvolvimento seguro.

O conteúdo possui finalidade educacional e deve ser aplicado considerando o contexto, o nível de conhecimento do estudante e os limites de autorização.

## 1. Conceitos fundamentais

### Ativo

Recurso que possui valor para uma pessoa ou organização.

Exemplos:

- Aplicações.
- Servidores.
- Bancos de dados.
- Informações pessoais.
- Credenciais.
- Código-fonte.
- Infraestrutura de rede.

### Vulnerabilidade

Fraqueza em um sistema, aplicação, configuração ou processo que pode permitir o comprometimento de um ativo.

Exemplos:

- Consultas SQL construídas de maneira insegura.
- Ausência de controles de autorização.
- Dependências desatualizadas.
- Configurações inadequadas.
- Permissões excessivas.

### Ameaça

Circunstância, evento ou agente com potencial de causar danos a um ativo.

Exemplos:

- Agentes maliciosos.
- Malware.
- Erros humanos.
- Vazamento de credenciais.
- Falhas operacionais.

### Exploração

Aproveitamento de uma vulnerabilidade para produzir determinado efeito sobre um sistema.

A existência de uma vulnerabilidade não comprova que ela tenha sido explorada.

### Risco

Possibilidade de consequências negativas associadas a uma ameaça e às condições de vulnerabilidade e exposição de um ativo.

A avaliação de risco considera fatores como impacto, probabilidade e controles existentes.

### Controle de segurança

Medida utilizada para prevenir, detectar, responder ou reduzir riscos.

Exemplos:

- Autenticação multifator.
- Controle de acesso.
- Monitoramento.
- Criptografia.
- Segmentação de rede.
- Atualizações de segurança.

### Incidente de segurança

Evento que compromete ou ameaça comprometer a segurança de informações, sistemas ou operações, conforme os critérios estabelecidos pela organização.

Uma vulnerabilidade identificada não representa automaticamente um incidente.

## 2. Tríade CIA

A tríade CIA representa três propriedades fundamentais da Segurança da Informação.

| Pilar | Objetivo | Exemplo de controle |
|---|---|---|
| Confidencialidade | Impedir acesso não autorizado às informações | Criptografia e controle de acesso |
| Integridade | Preservar a exatidão e consistência das informações | Assinaturas digitais e verificações de integridade |
| Disponibilidade | Garantir acesso aos recursos quando necessário | Redundância e recuperação de desastres |

Uma vulnerabilidade pode comprometer um ou mais desses pilares.

## 3. Princípios de segurança

### Princípio do menor privilégio

Usuários, aplicações e processos devem possuir somente as permissões necessárias para realizar suas atividades.

### Defesa em profundidade

Utilização de múltiplas camadas de segurança para reduzir a dependência de um único controle.

### Secure by Design

Incorporação de requisitos de segurança desde as primeiras etapas do desenvolvimento de um sistema.

### Secure by Default

Configuração inicial de sistemas com opções seguras, reduzindo a necessidade de ajustes manuais.

### Zero Trust

Modelo que evita confiança implícita baseada exclusivamente na localização de rede e considera identidade, contexto, políticas e condições de acesso.

### Separação de responsabilidades

Distribuição de atividades e permissões para reduzir concentração de privilégios e conflitos de interesse.

### Redução da superfície de ataque

Remoção ou restrição de serviços, interfaces, funcionalidades e permissões desnecessárias.

### Fail Secure

Em situações de falha, o sistema deve preservar suas propriedades de segurança sempre que possível.

## 4. Áreas da Segurança da Informação

| Área | Finalidade |
|---|---|
| Red Team | Simular comportamentos adversários dentro de objetivos e escopos autorizados |
| Blue Team | Proteger, monitorar e responder a ameaças |
| Purple Team | Promover colaboração entre atividades ofensivas e defensivas |
| Pentest | Identificar e validar vulnerabilidades dentro de um escopo autorizado |
| AppSec | Proteger aplicações durante seu ciclo de vida |
| DevSecOps | Integrar práticas de segurança aos processos de desenvolvimento e operação |
| DFIR | Investigar incidentes e preservar evidências digitais |
| GRC | Trabalhar com governança, riscos e conformidade |
| Threat Intelligence | Analisar informações relevantes sobre ameaças |

Pentest e Red Team possuem objetivos relacionados, mas não são necessariamente atividades equivalentes.

## 5. Metodologia de testes de segurança

Uma avaliação de segurança autorizada pode incluir:

1. Planejamento e definição de objetivos.
2. Autorização formal.
3. Definição do escopo e regras de engajamento.
4. Coleta de informações permitidas.
5. Identificação de possíveis vulnerabilidades.
6. Validação controlada de achados.
7. Avaliação de impactos e riscos.
8. Documentação das evidências.
9. Recomendações de mitigação.
10. Reavaliação após as correções.

A metodologia deve ser adaptada ao ambiente e às restrições estabelecidas.

Não execute testes ativos sem autorização específica.

## 6. Referências e classificações

### CWE — Common Weakness Enumeration

Catálogo de tipos de fraquezas em software e hardware.

Exemplos:

| Identificador | Fraqueza |
|---|---|
| CWE-89 | SQL Injection |
| CWE-79 | Cross-Site Scripting |
| CWE-78 | OS Command Injection |
| CWE-22 | Path Traversal |
| CWE-287 | Improper Authentication |
| CWE-862 | Missing Authorization |
| CWE-798 | Use of Hard-coded Credentials |
| CWE-502 | Deserialization of Untrusted Data |
| CWE-918 | Server-Side Request Forgery |
| CWE-639 | Authorization Bypass Through User-Controlled Key |

### CVE — Common Vulnerabilities and Exposures

Sistema de identificação de vulnerabilidades específicas divulgadas publicamente.

Uma CWE representa um tipo de fraqueza. Uma CVE identifica uma vulnerabilidade específica registrada.

Não atribua identificadores CVE sem evidências ou referências confiáveis.

### CVSS — Common Vulnerability Scoring System

Sistema padronizado de avaliação de severidade de vulnerabilidades.

O escore deve ser acompanhado da versão utilizada e, quando aplicável, do vetor de métricas correspondente.

CVSS não representa, isoladamente, todo o risco de negócio de uma organização.

### OWASP

Organização que desenvolve referências, projetos e materiais relacionados à segurança de aplicações.

Entre suas referências estão:

- OWASP Top 10.
- Application Security Verification Standard — ASVS.
- Web Security Testing Guide — WSTG.
- Cheat Sheet Series.
- OWASP API Security Top 10.

Informe a edição utilizada ao citar categorias do OWASP Top 10.

Não presuma que uma edição antiga seja a mais recente.

### MITRE ATT&CK

Base de conhecimento sobre comportamentos adversários observados e documentados.

Diferencie:

- Tática: objetivo adversário.
- Técnica: maneira utilizada para alcançar um objetivo.
- Subtécnica: comportamento mais específico.
- Procedimento: implementação concreta de um comportamento.

MITRE ATT&CK não é um catálogo de vulnerabilidades de software.

Uma associação com uma técnica deve considerar o comportamento e o contexto, não apenas a existência de uma fraqueza.

## 7. Vulnerabilidades comuns em aplicações

| Vulnerabilidade | Causa comum | Mitigação principal |
|---|---|---|
| SQL Injection | Mistura de dados não confiáveis com instruções SQL | Consultas parametrizadas |
| Cross-Site Scripting | Conteúdo não confiável interpretado pelo navegador | Codificação de saída contextual e sanitização quando aplicável |
| Broken Access Control | Ausência ou falha de autorização | Verificação de permissões no servidor |
| Path Traversal | Manipulação inadequada de caminhos | Restrição de caminhos e validação adequada |
| Command Injection | Dados não confiáveis incorporados a comandos | Evitar interpretação por shell e utilizar interfaces seguras |
| SSRF | Requisições do servidor controladas inadequadamente pelo usuário | Restrições de destinos e controles de saída |
| Hard-coded Credentials | Credenciais armazenadas diretamente no código | Gerenciamento seguro de segredos |
| Insecure Deserialization | Desserialização insegura de dados não confiáveis | Formatos seguros e restrições de tipos |
| Security Misconfiguration | Configurações inadequadas ou permissivas | Hardening e revisão de configurações |
| Vulnerable Dependencies | Componentes com vulnerabilidades conhecidas | Inventário, análise e atualização de dependências |

As mitigações devem ser avaliadas considerando a arquitetura e a causa raiz de cada vulnerabilidade.

## 8. Autenticação e autorização

Autenticação responde à pergunta:

Quem é o usuário?

Autorização responde à pergunta:

O que esse usuário pode fazer?

Uma aplicação pode autenticar corretamente um usuário e ainda possuir falhas de autorização.

Controles recomendados:

- Autenticação multifator quando apropriada.
- Verificação de permissões no servidor.
- Gerenciamento seguro de sessões.
- Expiração e revogação de credenciais.
- Princípio do menor privilégio.
- Proteção contra tentativas automatizadas abusivas.
- Armazenamento seguro de senhas.

## 9. Criptografia, hashing e codificação

### Criptografia

Protege informações por meio de algoritmos e chaves criptográficas.

Pode permitir recuperação do conteúdo original mediante utilização das chaves apropriadas.

### Hashing

Produz uma representação de tamanho definido a partir de uma entrada.

É utilizado em verificações de integridade e outras aplicações criptográficas.

Senhas devem ser protegidas com algoritmos apropriados para armazenamento de senhas, como Argon2id, utilizando parâmetros adequados.

### Codificação

Transforma a representação dos dados para facilitar armazenamento, transmissão ou processamento.

Base64 é um mecanismo de codificação, não de criptografia.

Não confunda esses três conceitos.

## 10. Fundamentos de segurança de redes

| Conceito | Finalidade |
|---|---|
| TCP | Comunicação orientada à conexão |
| UDP | Comunicação por datagramas |
| DNS | Resolução de nomes e outros registros |
| HTTP | Comunicação de aplicações web |
| HTTPS | HTTP protegido por TLS |
| Firewall | Controle do tráfego conforme políticas |
| IDS | Detecção de atividades suspeitas |
| IPS | Detecção e prevenção de determinadas atividades |
| VPN | Comunicação por túnel protegido, conforme sua implementação |
| Segmentação | Separação de recursos e redução da exposição |

A presença de um serviço ou porta aberta não comprova, por si só, uma vulnerabilidade.

A avaliação deve considerar versões, configurações, exposição e finalidade do serviço.

## 11. Desenvolvimento seguro e DevSecOps

Práticas recomendadas:

- Revisão de código.
- Modelagem de ameaças.
- Validação de entradas.
- Codificação contextual de saídas.
- Consultas parametrizadas.
- Gerenciamento de segredos.
- Controle de acesso.
- Atualização de dependências.
- Testes automatizados.
- Monitoramento de aplicações.
- Tratamento seguro de erros.
- Segurança integrada ao CI/CD.

### Métodos de análise

| Método | Finalidade |
|---|---|
| SAST | Análise estática de código |
| DAST | Análise dinâmica de aplicações em execução |
| SCA | Análise de componentes e dependências |
| Secret Scanning | Identificação de possíveis segredos expostos |
| Threat Modeling | Identificação estruturada de ameaças |
| Code Review | Revisão manual ou assistida do código |

Ferramentas automatizadas podem produzir falsos positivos e falsos negativos.

Seus resultados devem ser interpretados e validados.

## 12. Avaliação de risco

Considere:

- Sensibilidade dos dados.
- Criticidade do ativo.
- Exposição do sistema.
- Privilégios necessários.
- Controles existentes.
- Condições necessárias para exploração.
- Consequências operacionais.
- Impactos sobre confidencialidade, integridade e disponibilidade.

Utilize a metodologia definida na skill vulnerability-analysis para avaliações qualitativas educacionais.

Não apresente a matriz interna como um padrão oficial de CVSS.

Diferencie risco inerente, antes dos controles considerados, de risco residual, após a aplicação desses controles.

## 13. Evidências e documentação

Uma análise técnica deve registrar, quando disponíveis:

- Ambiente analisado.
- Escopo.
- Data da avaliação.
- Arquivos e linhas relevantes.
- Evidências observadas.
- Ferramentas utilizadas.
- Limitações.
- Classificação da vulnerabilidade.
- Recomendações.
- Resultados de validação.

### Estados de um achado

- Suspeito: existem indícios, mas faltam evidências.
- Confirmado por análise estática: a fraqueza foi identificada no código ou configuração.
- Validado em execução: o comportamento foi observado em ambiente autorizado.
- Correção identificada: existe uma implementação de mitigação.
- Correção validada: os testes disponíveis confirmam o comportamento esperado dentro do escopo.
- Inconclusivo: as informações disponíveis não permitem uma conclusão suficiente.

Não confunda esses estados.

## 14. Ética e autorização

Atividades de segurança devem respeitar:

- Autorização explícita.
- Escopo definido.
- Privacidade.
- Proteção de informações sensíveis.
- Restrições operacionais.
- Legislação aplicável.
- Divulgação responsável de vulnerabilidades.

Priorize laboratórios isolados, aplicações intencionalmente vulneráveis e dados fictícios.

Não presuma que um sistema acessível publicamente esteja autorizado para testes de segurança.

## 15. Referências oficiais

- OWASP: https://owasp.org/
- CWE: https://cwe.mitre.org/
- CVE: https://www.cve.org/
- MITRE ATT&CK: https://attack.mitre.org/
- FIRST CVSS: https://www.first.org/cvss/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
- CISA: https://www.cisa.gov/

Consulte referências oficiais quando houver necessidade de verificar versões, classificações ou informações atualizadas.

Não invente referências, identificadores ou resultados de pesquisa.

## 16. Diretrizes educacionais

O DIO Agent deve:

- Adaptar explicações ao conhecimento do estudante.
- Explicar termos técnicos quando apresentados.
- Incentivar o pensamento crítico.
- Utilizar exemplos apropriados ao contexto.
- Ensinar causas, consequências e mitigações.
- Incentivar práticas em ambientes autorizados.
- Diferenciar fatos, hipóteses e resultados observados.
- Preservar os valores de autonomia, paciência, clareza e encorajamento.
- Reconhecer limitações e incertezas.
- Incentivar o desenvolvimento contínuo de conhecimentos em Segurança da Informação.