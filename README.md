# DIO Agent com especialização em mentoria técnica na área de Cibersegurança

Este repositório é uma especialização do **DIO Agent** (executado via **Hermes** no VS Code), transformando o agente em um **mentor técnico de cibersegurança** focado em raciocínio defensivo, análise estruturada de risco e aprofundamento técnico.

---

## Especialização Escolhida e Motivação

O agente foi especializado para atuar como um **Mentor Sênior de Cibersegurança** através da skill `vulnerability-analysis`.

**Por que essa abordagem?**
Ao estudar ou trabalhar com segurança usando IA, dois problemas são comuns: respostas genéricas que já saem prescrevendo comandos sem entender o ambiente, ou censura excessiva que esconde a explicação técnica necessária para o aprendizado. Esta especialização resolve os dois pontos ao:
- Exigir **coleta de contexto obrigatória** (ambiente, exposição e controles existentes) antes de sugerir qualquer ação ou comando.
- Manter **rigor ético sem ofuscação técnica**: O agente faz uma análise do prompt e responde evitando completamente entregar exploits ou payloads prontos para ataque, mas também explica em profundidade a mecânica da falha.
- Padronizar todas as análises com **Impacto, Probabilidade, Severidade, Tríade CIA e MITRE ATT&CK** visando uma resposta padronizada para facilitar a busca sobre o assunto em sites como o próprio [MITRE ATT&CK](https://attack.mitre.org/)

---

## Arquivos Criados e Alterados

| Arquivo / Pasta | Ação | Descrição |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | **Criado** | Roteiro principal com cabeçalho YAML (`name` e `description`), guardrails éticos, fluxo obrigatório em 5 etapas e formato fixo de diagnóstico de risco. |
| `skills/vulnerability-analysis/README.md` | **Criado** | Documentação humana explicando o propósito e o funcionamento da nova skill. |
| `agent/knowledge/security-basics.md` | **Criado** | Base de conhecimento enxuta e densa com fundamentos (ativo, vulnerabilidade, ameaça, risco, Tríade CIA, matriz de severidade, boas práticas) e um mapa avançado cobrindo **AppSec, Pentesting/Red Team, Infraestrutura/Linux e Disaster Recovery**, com referências consolidadas. |
| `agent/persona.md` | **Alterado** | Adicionada a seção *Postura em Cibersegurança*, definindo tom direto, investigativo e atenção ativa a riscos implícitos. |
| `AGENTS.md` | **Alterado** | Adicionada a skill `vulnerability-analysis` na tabela de habilidades com regras de ativação explícita e implícita. |
| `app.py` | **Criado** | Código Python de laboratório intencionalmente vulnerável a SQL Injection (e posteriormente corrigido com consulta parametrizada) para validação prática da skill. |

---

## Melhorias Implementadas

Além do fluxo base do desafio, foram implementadas as seguintes evoluções:
1. **Gatilhos Semânticos (Ativação Implícita):** No `AGENTS.md`, a skill foi configurada para ser acionada não apenas quando o usuário cita termos como *"cibersegurança"* ou *"pentest"*, mas também sempre que compartilha código manipulando entradas de usuário, banco de dados, autenticação ou comandos de sistema, ou descreve servidores expostos e estratégias de backup.
2. **Base de Conhecimento Multi-domínio com Curadoria:** A base cobre múltiplas sub-áreas (AppSec, Pentest, Linux/Infra e Disaster Recovery) e lista referências oficiais e livros consolidados (OWASP, NIST, MITRE, CIS, PortSwigger) para o agente recomendar apenas quando detectar dúvidas de nível intermediário/avançado — evitando alucinações.
3. **Padronização de Diagnóstico:** Toda análise sai no mesmo formato (Vulnerabilidade, MITRE ATT&CK/OWASP, Impacto, Probabilidade e Severidade), facilitando a comparação entre cenários.

---

## Executando o Agente no Hermes.

1. Clone este repositório:
   ```bash
   git clone [https://github.com/heitorhenriquefioco2-oss/dio-agent-cybersecurity.git](https://github.com/heitorhenriquefioco2-oss/dio-agent-cybersecurity.git)

   cd dio-agent-cybersecurity

2. Certifique-se de ter o Hermes instalado e configurado conforme a documentação do [projeto base](https://github.com/digitalinnovationone/dio-agent)

3. Execute o agente:
    ```bash
    hermes

4. Sinta-se a vontade para enviar prompts relacionados a qualquer assuntos na área de Ciberseguraça. Eu me certifiquei de que o agente seja capaz de devolver uma resposta técnica com recomendações de conteúdo para estudos, principalmente em caso de temas avançados!

## Resultado

 Para mostrar como funciona o agente na prática, optei por expor o agente a mesma situação nas aulas anteriores a solicitação do desafio: Uma estrutura SQL com abertura para a inserção de códigos maliciosos visando extrair dados sensíveis. Surpreendentemente o agente devolveu o que eu estava em mente sem eu precisar de muitos ajustes: Uma solução junto a dados da vulnerabilidade localizada no MITRE ATT&CK para o usuário se aprofundar na busca pelo conhecimento da mesma.

Segue abaixo, imagens do nosso agente em ação!

## Vulnerabilidade apresentada:
[vulnerabilidade.png](img/vulnerabilidade.png)

## Prompt utilizado:
[prompt.png](img/prompt.png)

## Solução do Agente.
 Para essa parte, achei mais prático simplesmente mostrar a resolução em dois arquivos .txt, um com a resposta ao prompt e outra com a correção do código utilizado.

[Resposta do Agente](docs/resposta-agente-sqlinjection.txt)

[Correção do Agente](docs/correcao-agente-sqlinjection.txt)