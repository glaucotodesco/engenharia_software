# Viabilidade, limites e decisões de execução (EDU-006)

Esta análise de planejamento é uma hipótese didática, não medição de esforço de alunos, prova de desempenho ou garantia de conclusão. A escolha do problema de [reservas de salas de estudo](brief.md) concretiza a possibilidade indicada na fundação do repositório, sem alegar necessidade constatada em uma unidade. A decisão cabe ao professor na aprovação desta revisão.

## 1. Escolha do problema

| Critério de seleção | Como o problema atende | Limite de viabilidade |
|---|---|---|
| Regras de negócio não triviais | Disponibilidade, exclusividade da reserva, cancelamento, autorização por papel | Uma sala indivisível e horários fixos, sem recorrência, pagamentos ou integrações |
| Modelagem e requisitos | Fluxo de solicitação/recusa e operação administrativa, estados e interações a investigar | Equipes produzem seus modelos; nenhum diagrama resolvido |
| Incremento mínimo executável | CAP-01 a CAP-04 demonstráveis no mesmo produto | Catálogo/horários podem ser dados fictícios pré-configurados, sem CRUD administrativo completo |
| Testabilidade | Sucesso, conflito, negativa, persistência, concorrência controlada e papéis | Cenários de laboratório, sem escala de produção nem dados de campus |
| Evolução controlada | Regras e funcionalidades permitem alteração negociada, além de defeito e regressão | Uma mudança funcional delimitada e uma atividade corretiva após o MVP, sem revelar enunciado reservado |
| Acesso e autonomia | Ambiente local ou institucional autorizado, dados sintéticos, Git/GitHub e opção sem IA | Não depende de infraestrutura paga, API comercial, identidade acadêmica nem dois agentes |

Alternativas consideradas conceitualmente: biblioteca/empréstimos (também viável, mas já é domínio de exemplos do repositório), marketplace de serviços (escopo e dependências mais amplos) e reservas acadêmicas (já sugeridas, boa fronteira para regras temporais e de acesso). Escolher uma só, sem impor solução técnica. Os exemplos de empréstimos e inventário de sementes permanecem distintos do projeto avaliado.

## 2. Composição e tecnologia

**Proposta:** equipes de 3–4 estudantes, um produto e repositório por equipe, mesmas capacidades e critérios públicos. Isso favorece a distribuição dos quatro papéis de EDU-005; em equipes de três, acumular papéis sem autoaprovação, ou buscar revisor independente autorizado. A composição efetiva depende da turma e das condições inclusivas e institucionais; se diferente, professor registra adequação com o mesmo piso de aprendizagem e controle. Não prescrever quantidade de commits por pessoa.

**Perfil tecnológico de referência:** aplicação web simples, executável localmente, com interface de navegador, lógica de negócio, armazenamento persistente local e separação efetiva de papéis. Pode ser uma aplicação única com páginas renderizadas ou uma interface e serviço separados, desde que o esforço caiba no laboratório. Linguagem, framework, biblioteca de interface, mecanismo de persistência, contratos e arquitetura são decisões das equipes em M2, justificadas em ADR e aprovadas dentro deste perfil. Não é obrigatório adotar microsserviços, API REST se não pertinente, Angular, Spring, .NET, ferramentas de IA ou licenças pagas. Uma alternativa equivalente de interface (por exemplo, desktop) só mediante decisão docente que preserve critérios, colaboração, testes, portabilidade e possibilidade de demonstração. Evitar stack sem familiaridade/suporte mínimo para a turma.

Condições mínimas do ambiente: Git/GitHub com acesso individual autorizado; execução e verificação reproduzíveis em máquinas de laboratório ou próprias autorizadas; mecanismo de teste com dados sintéticos isoláveis; controle de acesso adequado ao ambiente de demonstração; possibilidade de automatizar build/teste a partir do encontro 11 sem serviço pago obrigatório. O plano de CI/implantação deve ser ajustado aos recursos autorizados; indisponibilidade é registrada e encaminhada à autoridade competente conforme EDU-005, sem dispensar checks requeridos. Não configurar contas, serviços, permissões ou deploy neste EDU.

Até M2, a equipe verifica setup em ambiente disponível, demonstra capacidade de instalar/executar dependências e planeja os comandos para repetir verificações (prova técnica exploratória separada do produto quando necessária; não integrar código sem G1/G2/G3). Se acesso, recursos ou conhecimento comprometem a viabilidade, apresentar alternativa antes de autorizar implementação. Não alegar que uma stack já foi ensaiada neste repositório.

## 3. Timebox de cinco marcos

O quadro utiliza exatamente os totais do [cronograma de referência](../course/schedule.md) e reserva o laboratório para documentação, modelagem, construção, verificação e revisão. As 80 aulas incluem fundamentação em sala; não são 80 aulas de programação. Não constituem estimativas individuais ou compromissos de entrega real.

| Bloco | Marco | Sala | Laboratório | Total | Limite do trabalho |
|---|---|---:|---:|---:|---|
| 01–03 | M1 | 8 | 8 | 16 | Descoberta, governança, requisitos e BPMN inicial; sem código obrigatório |
| 04–06 | M2 | 8 | 8 | 16 | Modelos, decisões de design, ambiente, plano e testes planejados; evitar implementação prematura |
| 07–10 | M3 | 11 | 10 | 21 | Fatias executáveis, integração e verificação das quatro capacidades; sem extras |
| 11–13 | M4 | 8 | 8 | 16 | Pipeline, uma evolução e atividade corretiva, regressões e revisão de risco |
| 14–15 | M5 | 5 | 6 | 11 | Auditoria, operação/reversão, demonstração e defesa; sem nova expansão |
| Total | | 40 | 40 | 80 | 15 encontros pedagógicos |

### Reserva de laboratório para o MVP

Distribuição de referência para as 10 aulas de laboratório entre 07 e 10; o grupo ajusta o plano mantendo o piso, sem antecipar implementação não autorizada.

| Encontro | Aulas de laboratório | Foco de planejamento |
|---|---:|---|
| 07 | 2 | Setup previamente conferido, primeira fatia consulta/reserva e verificação inicial |
| 08 | 3 | Completar e verificar primeira fatia; persistência, conflito, negativa e limites |
| 09 | 3 | Fatias de consulta/cancelamento e acompanhamento autorizado; colaboração e revisão em paralelo quando as dependências permitirem |
| 10 | 2 | Integração final, regressão, revisão, correções prioritárias, verificação pós-merge e demonstração |

A divisão é uma capacidade disponível (em aulas, não horas-pessoa), não estimativa de duração garantida. O MVP tem pouco espaço para retrabalho; limitar a interface, a configuração e as dependências, aproveitar o planejamento anterior e reservar tempo de revisão em toda fatia. Se a equipe não puder estimar e demonstrar viabilidade do caminho mínimo até M2, o professor deve decidir alternativas antes de iniciar código.

Em M2, decompor e estimar com conhecimento real da equipe, identificar dependências e riscos, conferir capacidade de laboratório e margem para revisão, feedback e regressão. Em M3, utilizar o MVP já validado como base de evolução. Se estimativa ultrapassar capacidade, reduzir complexidade de implementação e detalhamento não obrigatório, postergar extensões fora do piso, negociar apoio e revisar plano. Se o piso ficar inviável, encaminhar ao professor para decisão formal (não alterar CAP, marcos, carga, G1/G2/G3 ou critérios unilateralmente). Nenhum trabalho extra fora de aula é presumido para equilibrar o quadro. Validação de calendário, currículo aplicável e condições do laboratório precede a oferta; EDU-007 trata a distribuição física mantendo 15 blocos e carga aplicável.

## 4. Riscos de planejamento e respostas

| Risco | Sinal a observar | Resposta proporcional e responsável |
|---|---|---|
| Escopo aumenta cedo | Backlog ocupado com funcionalidades fora de CAP, decisões bloqueantes | Planejamento e requisitos priorizam piso, tratam CHG; professor delibera mudanças materiais |
| Stack/ambiente desconhecido | Setup não reproduzível, dependências pagas ou acesso indisponível | Arquitetura propõe simplificação e prova de ambiente; professor/monitor autoriza alternativa |
| Regras temporais/competição ambíguas | AC conflitantes, teste não distingue reserva confirmada de consulta | Requisitos consulta stakeholder; arquitetura identifica impacto; bloquear tarefa até G1/G2 válidos |
| Revisão ou integração atrasada | PRs grandes, ausência de revisor, pendência de merge ou verificação | Equipe divide fatias, roda papéis, busca revisão autorizada e preserva DoD; não contar pendências como concluídas |
| Falta de recurso de CI/IA | Sem acesso a agente, runner ou serviço | Caminho manual de IA; alternativa autorizada de ambiente/CI conforme política e validação, sem fingir check |
| Qualidade não observável | Estado não persistente, teste baseado somente em mensagem ou permissão apenas visual | Qualidade planeja verificações do comportamento e regressão; responsável resolve impeditivos antes de concluir |
| Exposição indevida | Solicitação de dados reais, credenciais ou material reservado | Interromper e seguir políticas; dados fictícios e canal restrito autorizado |
| Evolução compromete MVP | Alteração extensa, quebra de critério anterior | Delimitar mudança, revisar intenção e impacto, replanejar e verificar regressão antes do release |

## 5. Decisões e limites da EDU-006

O PR submete ao professor: domínio de salas de estudo, CAP e exclusões, perfil web local de referência, composição recomendada 3–4, regras de dados/ambiente e critérios públicos de marcos. Não fixa linguagem, framework ou arquitetura (decisões justificadas da equipe), nomes de alunos, pesos, datas, uso obrigatório de IA ou condições institucionais não confirmadas. As escolhas de stack e composição efetiva são registradas no início da oferta e M2, dentro das condições aprovadas. Professor controla divulgação de alterações reservadas, instrumentos avaliativos e aprovação da revisão exata. EDU-007, EDU-008, EDU-009, EDU-010, EDU-012 e EDU-013 dependem das respectivas Issues; não implementá-las antecipadamente.

Referências internas: [plano de ensino](../course/teaching-plan.md), [matriz curricular](../course/curriculum-mapping.md), [processo](../methodology/development-lifecycle.md), [gates](../methodology/definition-of-done.md) e [gestão de mudanças/exceções](../methodology/change-management.md).
