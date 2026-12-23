# Exemplo didático — execução incremental e rastreabilidade (EDU-005)

**SIMULAÇÃO:** inventário fictício de sementes, extensão do exemplo da EDU-004. Não é o projeto avaliado, código de solução, teste executado em software nem histórico de um repositório real. Todos os identificadores EX, números de Issues/PR hipotéticos, revisões simbólicas, pessoas e resultados deste exemplo são ilustrativos. Substituir o domínio se coincidir com o projeto aprovado. Em um trabalho real, usar links e SHAs reais, evidências observadas e decisões humanas identificáveis.

## 1. Intenção e prontidão

Visão: registrar retiradas unitárias para acompanhar o saldo. Stakeholder simulado confirma o escopo; reserva, concorrência, persistência distribuída e interface ficam fora **deste exemplo** (não assumidas como dispensáveis no produto real).

| Artefato | Conteúdo na revisão simbólica S1 |
|---|---|
| SPEC-EX-01/S1 | Retirada de uma unidade; saldo inicial não negativo; registrar evento somente no sucesso |
| REQ-EX-01 | Autorizar retirada somente se houver ao menos 1 unidade |
| AC-EX-01 (CA-EX-01 no modelo EDU-004) | Dado saldo 1, quando retirada válida, então saldo 0 e exatamente 1 evento de sucesso |
| AC-EX-02 (CA-EX-02 no modelo EDU-004) | Dado saldo 0, quando retirada solicitada, então rejeitar, manter saldo 0 e nenhum novo evento de sucesso |
| MODEL-EX-01 | Fluxo textual: verificar disponibilidade → autorizar e registrar a retirada, ou rejeitar sem mutação; modelo BPMN/UML real depende da atividade |
| TASK-EX-01 / Issue fictícia #101 | Resultado: atender os dois AC; base simbólica B1; arquivos da operação e testes autorizados; sem ampliar escopo |

G1: responsável por requisitos R e stakeholder S confirmam S1 no PR documental fictício #100; revisor Q examina modelos e critérios, integrador autorizado confirma o merge documental na revisão B1. G2: planejador P verifica dependências, riscos, casos positivo/negativo, tarefa e revisão; implementador I aceita responsabilidade; Q (não coautor) é revisor. A autorização de implementação depende da disponibilidade da intenção integrada em B1. Issue #101 passa de BACKLOG a PRONTA.

## 2. Construção, testes e integração

I começa branch fictícia `task-ex-01/retirada` a partir de B1; altera somente a operação e testes; commit referencia Issue #101. Abre PR fictício #201 (head H1; base B1) com referência à tarefa, critérios, diff, teste e declaração de assistência (ou execução manual). Estados: EM_EXECUCAO → EM_REVISAO. O seguinte quadro representa **resultados hipotéticos**, não execução.

| Caso | Vínculo | Condição e resultado esperado | Observação simulada em H1 |
|---|---|---|---|
| TEST-EX-01 | AC-EX-01 | saldo=1; retirar; saldo=0, evento +1 | SIMULADO: coincide |
| TEST-EX-02 | AC-EX-02 | saldo=0; retirar; rejeição, saldo=0, evento +0 | SIMULADO: coincide |
| TEST-EX-03 | AC-EX-01/02 | saldo=1; duas solicitações sequenciais: sucesso seguido de rejeição, saldo=0, evento total +1 | SIMULADO: coincide; não verifica concorrência |

Procedimento real esperado: preparar fixture sintética isolada, registrar estado inicial, executar comando de teste definido no projeto (aqui não se presume stack), inspecionar decisão, saldo e contagem de eventos; registrar saída/ambiente/revisão, inclusive falhas. Q compara critérios com teste/diff e verifica DoD; S confere significado do resultado. Se todas as condições reais satisfizessem G3, Q registraria aprovação de H1 e B1 e integrador autorizado faria merge pelo PR, formando revisão integrada simbólica M1A. A Issue permanece INTEGRADA enquanto a equipe verifica a main, reexecuta os casos exigidos, confere matriz e registra demonstração. Somente com verificações satisfatórias: CONCLUIDA e INC-EX-01. INC-EX-01 não é um marco acadêmico M1–M5.

### Visão da matriz de rastreabilidade após a conclusão hipotética

| REQ | AC | Modelo | TASK / Issue | PR / revisão | TEST | Decisão / incremento |
|---|---|---|---|---|---|---|
| REQ-EX-01 @S1 | AC-EX-01 | MODEL-EX-01 @S1 | TASK-EX-01 / #101 | #201 H1 → M1A | TEST-EX-01, TEST-EX-03 | SIMULADO G3 + conferência pós-merge; INC-EX-01 |
| REQ-EX-01 @S1 | AC-EX-02 | MODEL-EX-01 @S1 | TASK-EX-01 / #101 | #201 H1 → M1A | TEST-EX-02, TEST-EX-03 | SIMULADO G3 + conferência pós-merge; INC-EX-01 |

Busca inversa: TEST-EX-02 → AC-EX-02 → REQ-EX-01 @S1 → TASK-EX-01 → #201 H1/M1A. TEST-EX-03 cobre mais de um AC. Em produção acadêmica, substituir cada vínculo simbólico por caminho/link ou ID resolvível, com referência à revisão de cada artefato; preservar histórico.

## 3. Evolução, correção e troca de executor

**CHG-EX-01 (evolução):** stakeholder pede que retirada informe motivo não vazio. A regra não existia em S1; não implementá-la dentro de #101 por interpretação unilateral. Abrir Issue fictícia #102, analisar impacto (contrato, modelo, fluxo, validação, testes, interfaces e documentação); registrar prioridade e decisão competente. Após G1, SPEC-EX-01/S2 acrescenta REQ-EX-02 e AC-EX-03: dado saldo 1 e motivo ausente/vazio, rejeitar sem alterar saldo nem registrar evento de sucesso. Revisar condições de AC-EX-01/02 para entradas com motivo válido, preservando IDs/versão, links históricos a S1 e teste de regressão. Aprovado o PR documental, TASK-EX-02/#103 passa por G2 em nova base; TEST-EX-04 (motivo vazio) e TEST-EX-01/02/03 revisados verificam S2. G3 e pós-merge próprios geram INC-EX-02; feedback não substitui autorização.

**BUG-EX-01 (correção):** após integrar uma revisão, observa-se evento de sucesso indevido em tentativa com saldo zero (violação de AC-EX-02, não regra nova). Registrar reprodução, versão integrada, resultado esperado/observado, impacto e Issue fictícia #104. Se verificação pós-merge da tarefa ainda estiver pendente, manter tarefa BLOQUEADA/aberta, vinculada ao BUG. Se concluída anteriormente, abrir BUG com vínculo ao incremento; corrigir em outra branch, G2, regressão e G3, verificar nova main e resolver impedimento. Não alterar o critério para aceitar o resultado incorreto.

**Retomada A → B → sem IA:** antes da construção, pessoa I pode usar agente A para analisar tarefa e depois outro agente B, ou nenhum. O pacote de transferência é: revisão B1, SPEC-EX-01/S1, REQ/AC e modelo acima, TASK-EX-01/#101, escopo/não escopo, regras e permissões, branch/HEAD, arquivos alterados, testes efetuados (ou não executados), impedimentos e próximo passo. B ou a pessoa recupera contexto pelos artefatos e verifica validade da base e testes; não depende do chat de A. Se B não tem terminal/GitHub, prepara proposta; a pessoa autorizada verifica, executa e publica. Em todos os caminhos R, Q e integrador mantêm autoridade e a mesma DoD; nenhuma IA é necessária.

## 4. Mesa de decisão para discussão

Em cada cenário isolado, assumir os outros pré-requisitos satisfeitos quando pertinentes. Resultados abaixo são expectativas do procedimento, não auditoria de permissões nem testes de produto.

| Cenário | Decisão esperada |
|---|---|
| Intenção ambígua ou G1 ausente | Não autorizar tarefa de código; voltar à intenção |
| G2 pendente | Não iniciar implementação |
| Revisor é coautor do PR | Não autorizar merge; buscar revisor independente |
| Teste exigido falha ou não foi executado | Não autorizar merge; corrigir/reverificar |
| H1 aprovado, novo commit H2 | Aprovação H1 perde validade; revisar H2 e repetir checks aplicáveis |
| Base mudou depois da revisão | Analisar impacto e revalidar antes da integração |
| G3 satisfeito, merge ainda não executado | Não concluir Issue |
| Merge ocorreu, conferência pós-merge falhou | BLOQUEADA, correção/reversão autorizada e nova verificação |
| Nova regra sem CHG e G1 revisado | Retorno ao BACKLOG/intenção; não ampliar o diff |
| Agente indisponível, estudante executa com mesmos artefatos e gates | Caminho manual válido; resultado elegível à conclusão quando pós-merge satisfeito |

Ver [ciclo](../methodology/development-lifecycle.md), [gates](../methodology/definition-of-done.md), [colaboração](../methodology/collaboration-workflow.md), [mudanças](../methodology/change-management.md) e [agentes](../methodology/agent-governance.md). Pergunta formativa: quais informações faltariam se outro estudante recebesse somente o PR? Como recuperar a intenção e distinguir defeito de mudança?
