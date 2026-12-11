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
![vulnerabilidade.png](img/vulnerabilidade.png)

## Prompt utilizado:
![prompt.png](img/prompt.png)

## Solução do Agente.
 Para essa parte, achei mais prático simplesmente mostrar a resolução em dois arquivos .txt, um com a resposta ao prompt e outra com a correção do código utilizado.

<details>
<summary><b>Clique para ver a Resposta do Agente</b></summary>

```text
Contexto: código do próprio projeto, laboratório local. Validei com uma fixture descartável usando o schema original (usuarios: id, username, password). Nada foi testado fora desse ambiente.

DIAGNÓSTICO

Vulnerabilidade: SQL Injection (injeção de SQL) no login, com bypass de autenticação.

Mapeamento:
- MITRE ATT&CK: T1190 (Exploit Public-Facing Application) — explorar a aplicação para executar SQL não confiável. Se a função só é chamada localmente/internamente, a exposição é menor, mas o mecanismo é o mesmo. O acesso obtido mapa como T1078 (Valid Accounts).
- OWASP Top 10 2021: A03 - Injection.
- CWE-89: Improper Neutralization of Special Elements used in an SQL Command.

Impacto: Crítico. O atacante autentica sem saber a senha e entra como a primeira linha da tabela de usuários. Afeta confidencialidade e integridade dos dados visíveis porquele perfil; se o mesmo padrão estiver em outras consultas, abre exfiltração/alteração. Esta função só devolve "Acesso Permitido!", então o alvo direto é o acesso, não a exfiltração por ela.

Probabilidade: Alta quando a entrada do login é atingível de fora (formulário, API). Se só recebe dados internos confiáveis, cai — mas isso não é controle.

Severidade: Crítica.

COMO A FALHA FUNCIONA

O f-string monta a SQL antes de o SQLite parser. Um valor como

' OR '1'='1' --

no campo de usuário transforma a consulta em algo equivalente a:

SELECT * FROM usuarios WHERE username = '' OR '1'='1' --' AND password = '...'

O apóstrofo fecha o literal de texto; OR '1'='1' é sempre verdadeiro; -- comenta o restante da linha, incluindo a checagem de senha. O driver não separa "código" de "dado": tudo que chega vira parte da query. O campo senha é igualmente vulnerável. SELECT * + fetchone() devolve a primeira linha, então qualquer conta serve.

Exemplo ilustrativo apenas para o seu banco local. Não use em sistemas de terceiros.

A correção não é escapar apóstrofos: isso é frágil e depende de contexto/encoding. É consulta parametrizada.

O QUE FOI FEITO EM app.py

- Parâmetros (?): a SQL é preparada com placeholders e os valores vão ao driver separados. Depois do parsing, nenhum caractere da entrada pode virar sintaxe. Apóstrofo legítimo (o'brien) passa a funcionar.
- Senha guardada como hash PBKDF2-HMAC-SHA256 com salt aleatório por usuário (600 mil iterações) e comparação em tempo constante (hmac.compare_digest). Isso também corrige o armazenamento em texto claro.
- Mensagem genérica em falhas e tratamento de sqlite3.Error sem expor detalhes internos.
- contextlib.closing fecha a conexão mesmo em erro; busca só a coluna necessária.

Atenção ao contrato: a coluna password agora deve conter o hash, não a senha em texto puro. Com o banco antigo em texto puro, o login novo nega tudo — é falha segura, mas exige migração: ler cada senha em texto puro, gerar o hash e atualizar a linha. A fixture antiga confirmou esse comportamento (negava credencial válida e injeção).

VALIDAÇÃO RODEIA DE VERDADE (fixture descartável, schema original)

- Credenciais válidas: vulnerável Permitido / corrigido Permitido
- Senha errada: Negado / Negado
- Usuário inexistente: Negado / Negado
- Injeção no usuário: Permitido / Negado
- Injeção na senha: Permitido / Negado
- Campos vazios: Negado / Negado
- Apóstrofo legítimo no usuário (o'brien): OperationalError (crash) / Permitido

Asserts da versão corrigida: OK. E a checagem de migração: com a fixture antiga em texto puro, a versão corrigida retorna "Acesso Negado." para credencial válida e para a injeção.

Arquivo alterado: C:\dio-agent\app.py (a API fazer_login e as mensagens originais foram mantidas). Backup da versão vulnerável: C:\Users\heitor\AppData\Local\hermes\cache\scratch\appsec_demo\vulnerable_app.py. Não fiz commit; revise com git diff e commit quando quiser.

OUTRAS QUESTÕES

- Sem limite de tentativas: força bruta continua possível (T1110.001). Adicione throttle/lockout por conta e IP, backoff e monitoramento.
- Esta função retorna uma string, não cria sessão. Autenticação de verdade exige sessão/token no servidor; nunca confie em uma flag vinda do cliente.
- Não logue senhas (nem hashes em claro); registre falhas com o identificador do usuário, sem segredos.

Observação: o commit HEAD já traz uma correção com esquema e nomes diferentes (tabela users, coluna password_hash, função login, banco users.db). Como o pedido era corrigir o app.py atual, mantive a API e o schema originais — só o conteúdo da coluna password passa a ser hash. Se preferir a versão do HEAD: git checkout HEAD -- app.py.

PARA APROFUNDAR

- OWASP Cheat Sheet: SQL Injection Prevention Cheat Sheet; OWASP Top 10 2021 - A03 Injection.
- CWE-89.
- MITRE ATT&CK: T1190, T1078, T1110.
- PortSwigger Web Security Academy — laboratórios de SQL Injection (ambiente controlado).
- The Web Application Hacker's Handbook (Stuttard & Pinto).
```

</details>

<details>
<summary><b>Clique para ver a Solução do Agente</b></summary>

```python
"""Login com consulta parametrizada e senha armazenada como hash PBKDF2-HMAC-SHA256.

Contrato de dados: a coluna `password` de `usuarios` deve conter o hash gerado
por `hash_password()` (formato pbkdf2_sha256$iteracoes$salt$hash). Senhas em
texto puro deixam de autenticar — migrar os registros antes de publicar.
"""

import contextlib
import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados.db"
ALGORITHM = "pbkdf2_sha256"
ITERATIONS = 600_000
SALT_BYTES = 16


def hash_password(senha: str, salt: bytes | None = None) -> str:
    """Gera o hash com salt aleatório por senha."""
    if salt is None:
        salt = os.urandom(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, ITERATIONS)
    return f"{ALGORITHM}${ITERATIONS}${salt.hex()}${digest.hex()}"


def verify_password(senha: str, armazenada: str) -> bool:
    """Compara em tempo constante a senha recebida com o hash armazenado."""
    try:
        algorithm, iterations, salt_hex, digest_hex = armazenada.split("$")
        if algorithm != ALGORITHM:
            return False
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
        iterations = int(iterations)
    except (ValueError, AttributeError, TypeError):
        return False

    candidate = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, iterations)
    return hmac.compare_digest(candidate, expected)


def fazer_login(usuario: str, senha: str) -> str:
    if not usuario or not senha:
        return "Acesso Negado."

    try:
        # contextlib.closing garante o close() mesmo se a consulta falhar.
        with contextlib.closing(sqlite3.connect(DB_PATH)) as conexao:
            cursor = conexao.cursor()
            # Parâmetros (?): o driver envia o valor separado da instrução SQL,
            # então nenhum caractere da entrada pode alterar a estrutura da query.
            cursor.execute(
                "SELECT password FROM usuarios WHERE username = ?",
                (usuario,),
            )
            linha = cursor.fetchone()
    except sqlite3.Error:
        # Mensagem genérica: não revela detalhes internos nem se o usuário existe.
        return "Acesso Negado."

    if linha is None:
        return "Acesso Negado."

    if verify_password(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."


if __name__ == "__main__":
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    print(fazer_login(usuario, senha))
```

</details>