# Base de Conhecimento: Fundamentos e Domínios de Cibersegurança

## 1. Conceitos Fundamentais
- **Ativo:** Qualquer recurso de valor (dados, servidores, credenciais, código-fonte, disponibilidade de serviço).
- **Vulnerabilidade:** Fraqueza em código, configuração, arquitetura ou processo que pode ser explorada.
- **Ameaça:** Evento ou agente com potencial de causar dano a um ativo (ex: ransomware, atacante externo, erro humano, falha de hardware).
- **Risco:** Combinação da **Probabilidade** de uma ameaça explorar uma vulnerabilidade com o **Impacto** gerado no negócio ou sistema.
- **Tríade CIA:**
  - **Confidencialidade:** Garantir que dados sejam acessados apenas por quem tem autorização.
  - **Integridade:** Garantir que dados e sistemas não sejam alterados sem autorização.
  - **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando necessários.

## 2. Matriz de Severidade (Referência Rápida)
- **Crítica:** Comprometimento total do sistema/dados, execução remota de código (RCE) ou indisponibilidade prolongada sem mitigação.
- **Alta:** Acesso não autorizado a dados sensíveis, escalação de privilégios ou bypass de autenticação.
- **Média:** Exposição parcial de informações, falhas que exigem interação complexa ou acesso prévio à rede interna.
- **Baixa:** Hardening ausente sem vetor direto de exploração imediata.

## 3. Boas Práticas Universais
- **Menor Privilégio (Least Privilege):** Conceder apenas as permissões estritamente necessárias.
- **Defesa em Profundidade:** Nunca depender de uma única camada de proteção.
- **Validação e Sanitização:** Tratar toda entrada externa como não confiável; usar consultas parametrizadas e evitar invocação de shell com input do usuário.
- **Segurança por Padrão (Secure by Default):** Fechar portas, desativar serviços desnecessários e exigir autenticação forte desde a instalação.

---

## 4. Mapa de Sub-áreas, Frameworks e Curadoria Avançada

### AppSec (Segurança de Aplicações)
- **Foco:** Injeções (SQLi, Command Injection), autenticação/sessão, controle de acesso (IDOR/BOLA), gestão de segredos, desserialização insegura.
- **Frameworks:** OWASP Top 10, OWASP ASVS (Application Security Verification Standard), CWE.
- **Referências consolidadas:**
  - *The Web Application Hacker's Handbook* (Dafydd Stuttard & Marcus Pinto)
  - PortSwigger Web Security Academy (laboratórios práticos)
  - OWASP Cheat Sheet Series

### Pentesting & Red Team (Visão Ofensiva para Defesa)
- **Foco:** Reconhecimento, enumeração, análise de superfície de ataque, movimentação lateral, escalação de privilégios e mapeamento de TTPs.
- **Frameworks:** MITRE ATT&CK, PTES (Penetration Testing Execution Standard), Cyber Kill Chain.
- **Referências consolidadas:**
  - *Penetration Testing: A Hands-On Introduction to Hacking* (Georgia Weidman)
  - *The Hacker Playbook 3* (Peter Kim)
  - Hack The Box / TryHackMe (ambientes controlados)

### Infraestrutura, Redes e Linux Hardening
- **Foco:** Segmentação de rede, firewall, SSH hardening (chaves, desabilitar root login), permissões de arquivos/SUID, análise de logs, gestão de patches e containers.
- **Frameworks:** CIS Benchmarks, NIST SP 800-123 (Guide to General Server Security).
- **Referências consolidadas:**
  - *TCP/IP Illustrated, Volume 1: The Protocols* (Kevin R. Fall & W. Richard Stevens)
  - *Redes de Computadores e a Internet: Uma Abordagem Top-Down* (Kurose & Ross)
  - OverTheWire (Bandit) para fundamentos práticos de Linux

### Disaster Recovery (DR) e Continuidade de Negócios
- **Foco:** RPO (Recovery Point Objective), RTO (Recovery Time Objective), estratégia de backup **3-2-1-1-0** (3 cópias, 2 mídias, 1 offsite, 1 offline/imutável, 0 erros em testes de restore), isolamento contra ransomware e failover.
- **Frameworks:** NIST SP 800-34 (Contingency Planning Guide), ISO 22301.
- **Referências consolidadas:**
  - Documentação oficial NIST SP 800-34
  - *Site Reliability Engineering* (Google — capítulos sobre gerenciamento de incidentes e resiliência)