# Desafio-Guard-AI
Este repositório apresenta a evolução do **DIO Agent** (baseado no projeto original [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent)) para atuar como um **mentor e analista de cibersegurança** executado no **Antigravity IDE**.

## Arquivos Criados e Alterados

Abaixo estão os arquivos criados e ajustados para especializar o agente e adicionar a melhoria escolhida:

- `skills/vulnerability-analysis/SKILL.md`: Roteiro operacional seguido pelo agente (`name` e `description` definidos) para conduzir análises de vulnerabilidade com foco em contexto, avaliação de risco (impacto, probabilidade e severidade) e orientação defensiva.
- `skills/vulnerability-analysis/README.md`: Documentação voltada para pessoas explicando o propósito, o fluxo de análise e exemplos de uso da skill `vulnerability-analysis`.
- `skills/security-test/SKILL.md` *(e documentação associada, se aplicável)*: Skill adicional criada como melhoria do desafio para orientar a execução e validação de testes de segurança em ambiente de laboratório, verificando se as falhas identificadas foram efetivamente mitigadas.
- `agent/knowledge/security-basics.md`: Base de conhecimento com conceitos fundamentais de segurança, incluindo diferença entre vulnerabilidade, ameaça e risco, tríade **CID** (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.
- `agent/persona.md`: Ajuste de persona para que o agente atue como mentor técnico de cibersegurança, fazendo perguntas de contexto antes de sugerir comandos ou soluções e guiando o raciocínio defensivo.
- `AGENTS.md`: Atualização da tabela de skills para registrar `vulnerability-analysis` (e `security-test`), permitindo que o agente identifique quando acionar cada habilidade.

> **Observação:** Todos os arquivos e pastas listados acima existem neste repositório e contêm instruções e referências utilizadas durante os testes em laboratório.

---

## Como Rodar o Agente no Antigravity IDE

### 1. Preparação do Ambiente
1. Instalar o **Antigravity IDE** a partir da documentação/página oficial do Google Antigravity e autentique sua conta.
2. Clonar ou baixar este repositório em sua máquina local e abra a **pasta raiz do projeto** no Antigravity IDE.

### 2. Execução na Pasta do Projeto
> **Atenção:** Abra o workspace ou terminal integrado diretamente na **pasta raiz do projeto** antes de interagir com o agente. Rodar fora da pasta do projeto impede que o agente encontre corretamente os arquivos locais de `skills/`, `agent/` e `AGENTS.md`.

- **No Antigravity IDE:** Abra a pasta do projeto como workspace, utilize o painel lateral do agente (ou o terminal integrado aberto na raiz do repositório) e envie seus prompts ou referencie arquivos com `@` conforme necessário.

---

## Fluxo de Teste e Melhoria Escolhida

### Validação em Laboratório (`app.py` e Cenário de Infraestrutura)
1. **Código vulnerável (`app.py`):** Simulação de um fluxo de login montando consulta SQL por concatenação direta da entrada do usuário, solicitando ao agente uma análise com perspectiva de AppSec (identificação da falha, explicação da exploração, referência ao MITRE ATT&CK e reescrita segura).
2. **Correção e revalidação:** Substituição pela consulta parametrizada e nova verificação para confirmar a mitigação do *SQL Injection*.
3. **Perguntas de contexto:** Descrição de cenários de laboratório (como um servidor Ubuntu exposto ou configurações inseguras) para validar que o agente solicita contexto antes de sugerir comandos.

### Melhoria Escolhida: Skill `security-test`
Além dos artefatos principais de análise de vulnerabilidade, foi criada a skill **`security-test`** para estruturar a etapa de **testes de segurança** em ambiente controlado. Essa melhoria ajuda a:
- Padronizar a verificação prática após alterações de código ou configuração.
- Conectar a análise teórica/estática da vulnerabilidade com a validação da correção aplicada.
- Reforçar a disciplina de testar apenas em sistemas e códigos próprios de laboratório.

---

## Evidências do Laboratório (Prints)

> Substitua os espaços abaixo pelos prints reais capturados durante seus testes no Antigravity IDE:

### 1. Análise do `app.py` (Falha, Exploração, MITRE ATT&CK e Correção)
<img width="1699" height="955" alt="Captura de Tela 2026-12-17 às 15 44 28" src="https://github.com/user-attachments/assets/5d9ffd8f-7154-44d9-b611-a059c9b25997" />
<img width="855" height="482" alt="Captura de Tela 2026-12-17 às 15 44 45" src="https://github.com/user-attachments/assets/a5e0dec2-605f-469a-9e3e-06f7813d9df0" />
<img width="851" height="484" alt="Captura de Tela 2026-12-17 às 15 45 04" src="https://github.com/user-attachments/assets/71bc7e4f-add7-47dc-a859-f15e1fddc639" />
<img width="1679" height="957" alt="Captura de Tela 2026-12-17 às 16 22 35" src="https://github.com/user-attachments/assets/d6b1bdb8-d0a9-407f-961d-33f8c068d513" />

### 2. Comparação com Chat Genérico (Opcional)
<img width="1700" height="1000" alt="Captura de Tela 2026-12-17 às 16 27 43" src="https://github.com/user-attachments/assets/3916149c-0cb8-4aa6-bc32-a18b7a05b77f" />
<img width="1696" height="1000" alt="Captura de Tela 2026-12-17 às 16 27 55" src="https://github.com/user-attachments/assets/9a07f1b3-9b29-4996-a4a2-39633d4521d4" />

---

## Aviso de Uso Ético

Todo o conteúdo, cenários e testes descritos neste projeto foram executados exclusivamente em ambientes e códigos de laboratório próprios, com finalidade educacional e defensiva.
