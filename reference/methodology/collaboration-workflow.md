# Colaboração Git/GitHub, testes e evidências — EDU-005

Procedimento dos repositórios das equipes, subordinado ao [ciclo incremental](development-lifecycle.md) e aos [gates](definition-of-done.md). A disciplina adota Git/GitHub como ambiente de colaboração, mas não exige cliente de Git, IDE, agente, API, plugin ou serviço pago específico. Orientações são regras didáticas propostas; não configuram nem garantem enforcement técnico.

## 1. Preparar e registrar a Issue

1. Conferir o repositório correto, revisão da main e instruções canônicas; consultar SPEC/REQ/AC ou objetivo documental e suas aprovações.
2. Abrir ou localizar TASK/Issue com responsáveis, dependências e critérios, registrar G2/DoR e o estado PRONTA. Referenciar links reais e revisão-base, não criar duplicatas. Artefatos de descoberta recebem uma Issue documental apropriada.
3. Se houver impedimento, atualizar a Issue para BLOQUEADA, registrar motivo e próxima ação conforme [mudanças e exceções](change-management.md). Não iniciar o trabalho dependente.

## 2. Branch, commits e isolamento

- A main recebe alterações por PR; não trabalhar diretamente na main, nem alterar histórico integrado. Cada tarefa pronta tem branch identificável, por exemplo `task-001/validar-retirada`, ou branch de documentação com TASK associado. Uma branch pode envolver tarefas relacionadas se justificadas e autorizadas; cada TASK deve estar rastreado e cada uma ter critérios e evidências.
- Para registrar a base, atualizar as referências remotas e anotar o SHA da main. Exemplos de comandos (quando o terminal estiver disponível, remoto origin e nome de branch conferidos, sem alterações locais pendentes):

```bash
git fetch origin main
git switch main
git pull --ff-only origin main
git rev-parse HEAD
git switch -c task-001/validar-retirada
```

Se houver alterações locais, divergência de histórico, permissão ou repositório incorreto, parar e resolver com a equipe; não usar comandos destrutivos para "limpar" trabalho alheio. Uma interface gráfica equivalente é válida. O exemplo é instrutivo, não execução no projeto.

- Fazer commits pequenos e coerentes, com ID e intenção; padrão mínimo: `tipo(TASK-nnn): descrição objetiva`. Tipos sugeridos: feat, fix, docs, test, refactor, chore. Não contar commits como métrica de contribuição. Registrar a participação real, não simular autoria nem compartilhar credenciais.
- Antes de publicar, conferir arquivos modificados, diff e dados sensíveis. Usar caminhos específicos ao adicionar arquivos, não inserir dependências geradas, credenciais, dados reais ou logs privados. Exemplo de mensagem: `feat(TASK-001): validar disponibilidade na retirada`. Após revisão local, publicar a branch autorizada (não a main); a equipe pode usar Git CLI ou interface gráfica. Não executar comandos de origem externa não verificada.

## 3. Tarefa pronta para PR

Executar e inspecionar os casos definidos no plano. Abrir PR para main como proposta e solicitar revisor humano elegível. PR em rascunho pode apoiar colaboração antes da DoD pré-revisão, mas não representa entrega pronta. A Issue permanece EM_EXECUCAO até satisfazer DoD pré-revisão e solicitar G3. Registrar no PR:

| Informação | Evidência mínima |
|---|---|
| Escopo e vínculo | TASK/Issue, SPEC/REQ/AC (ou objetivo/CA documental), revisão-base e decisões G1/G2 |
| Alteração | Resumo e diff de código/modelos/testes/documentação; riscos e não escopo |
| Verificações | TEST/AC, ambiente, procedimento/comando, SHA testado, resultado observável, falhas/não executado e justificativas |
| Revisão | Revisor humano não autor/coautor, parecer, resolução de comentários, checks exigidos e aprovação vinculada ao head/base |
| Autoria e IA | Responsável humano, contribuição real, agente/modelo quando conhecido (ou “não informado”), papel, limites e verificações; se sem IA, declarar |
| Integração | Decisão/autorização, merge e SHA integrado após integração, conferência na main |

Referenciar a Issue com link/menção explícita no PR e na Issue (ex.: `Refs #12`). Evitar palavras de encerramento automático no corpo e commits (como `Closes` ou `Fixes` com número de Issue) e associação que feche automaticamente a Issue ao mesclar: esta disciplina exige DoD pós-merge antes do encerramento. Se houver fechamento automático indevido, reabrir e registrar o estado real. A descrição do PR é evidência, não lugar para reproduzir prompt ou conversa privada.

## 4. Revisão, integração e encerramento

1. Revisor examina o diff arquivo a arquivo, confronta o comportamento com AC e escopo, avalia testes/inspeções, regressão, risco e consistência. Solicita mudanças ou aprova explicitamente a revisão exata; autor responde com evidências, não apenas marca comentários resolvidos.
2. Novo commit no head invalida aprovação G3 anterior; atualizar evidências e solicitar nova revisão. Se main avançar, avaliar compatibilidade, atualizar branch quando necessário de forma segura, rever diff/risco e checks; reaprovar G3 se a base/revisão considerada mudar. Não integrar com conflito, falha, requisito obrigatório pendente ou autorização vencida.
3. O integrador autorizado confere G3, status e proteções aplicáveis, head/base, identidade da branch e método de merge aprovado no acordo da equipe. Usar o fluxo normal do PR (merge ou squash autorizado, preservando vínculo e autoria real); nunca usar bypass, desabilitar proteção ou integração autônoma por agente.
4. Efetuar merge e registrar SHA integrado, mudar a Issue para INTEGRADA; conferir a main e relação com o conteúdo aprovado (em squash os SHAs podem diferir), executar verificações pós-merge pertinentes. Se falhar, não concluir; aplicar gestão de defeito/reversão autorizada.
5. Atualizar rastreabilidade, registro de incremento/backlog e evidências de aprendizagem. Somente com DoD pós-merge aprovada, marcar CONCLUIDA e encerrar Issue com link de PR/SHA/evidências e limitações. Acompanhar a pendência se o trabalho estiver integrado mas não validado.

O GitHub pode oferecer proteção de branch, revisão e checks exigidos conforme configuração e acesso. EDU-013 tratará configuração e testes de enforcement. Enquanto mecanismo técnico não estiver disponível, aplicar controles procedimentais e revisão humana; não afirmar equivalência automática de segurança. Não contornar qualquer controle existente. Integração de tarefas do repositório da disciplina segue aprovação explícita do professor, diferente do PR ordinário do produto.

## 5. Planejar e executar verificação

### Estratégia mínima

- Relacionar cada AC a pelo menos um TEST/inspeção que confronte resultado esperado e observado. Um teste pode cobrir vários critérios; um critério complexo pode exigir vários testes. Sem evidência suficiente, o requisito não está validado.
- Caso principal, caso negativo (regra rejeitada, entrada inválida ou autorização ausente quando aplicável) e limites pertinentes; registrar decisões justificadas se caso não se aplica. Testar comportamento, não apenas se o código compila ou se o teste concorda com a implementação.
- Testes unitários, de integração/contrato, de sistema/aceitação e regressão conforme risco e stack; usar ambiente autorizado e dados sintéticos. Para requisito não funcional, definir métrica, limiar aceito, condições/ambiente e evidência, sem inventar medidas.
- Para documentação/modelos, inspeção de coerência, consistência da UML/BPMN, requisitos/links e decisões. Não criar teste fictício de software para documento. Para defeito, reproduzir quando possível e demonstrar regressão no comportamento aprovado.
- No encontro 11, introduzir pipeline de CI/CD e execução automatizada conforme [cronograma](../course/schedule.md). Até lá, verificações executáveis/manuais são aceitas quando previstas; registrar o procedimento para repetição. Depois, executar checks pertinentes; se CI estiver indisponível, registrar exceção e aplicar procedimento aprovado sem dispensar check requerido nem inventar status. Nunca executar deploy fora de ambiente autorizado.

### Registro mínimo de um resultado

| Campo | Descrição |
|---|---|
| TEST e AC | IDs e referência à revisão da especificação |
| Condições | Ambiente/versão, dados sintéticos e precondições |
| Procedimento | Comando seguro, execução manual ou referência ao check/relatório |
| Esperado | Resultado definido pelo AC e seus limites |
| Observado | Resultado real, saída sanitizada e referência de evidência |
| Revisão e autoria | SHA testado, executor humano, data, ambiente |
| Estado | PASSOU / FALHOU / NAO_EXECUTADO / NAO_APLICAVEL (justificativa e revisão); não registrar PASSOU se apenas previsto |

Resultados de checks verdes não validam por si só intenção, cobertura ou competência. Se agente criar testes, pessoa responsável verifica sua adequação, observa execução e examina se um erro faria teste falhar. Em PR de código, não marcar teste planejado ou sugerido como realizado. Não publicar logs completos, credenciais, notas de estudantes ou dados de produção.

## 6. Referências de funcionamento da plataforma

Documentação técnica oficial consultada em 23/12/2026, para verificar o funcionamento do meio de colaboração, não para fundamentar eficácia pedagógica. Regras de fluxo, fechamento pós-merge e revisão exata são escolhas desta disciplina.

- [About pull requests](https://docs.github.com/en/pull-requests/get-started/about-pull-requests): proposta e revisão antes de integrar alterações entre branches.
- [Reviewing proposed changes in a pull request](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request): revisão, aprovação e solicitação de mudanças.
- [Using keywords in issues and pull requests](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-keywords-in-issues-and-pull-requests): palavras que vinculam e fecham Issues automaticamente ao mesclar.
- [About protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches): regras de proteção, revisão e checks; disponibilidade depende de repositório/plano/configuração.

Nenhuma proteção, Project, CI ou permissão foi criada por EDU-005. O exemplo end-to-end está em [execução incremental sintética](../examples/incremental-workflow.md); formatos definitivos em EDU-008/013.
