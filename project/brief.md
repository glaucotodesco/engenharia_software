# Enunciado público — Reservas de salas de estudo

**EDU-006 | Versão proposta para aprovação docente | Domínio fictício original.**

## 1. Situação-problema

Uma instituição acadêmica fictícia dispõe de salas de estudo compartilhadas por seus estudantes. No cenário proposto, a consulta de disponibilidade e o registro de reservas são feitos de forma dispersa, o que gera incerteza sobre horários livres e possibilidade de duas pessoas solicitarem o mesmo horário. Quem administra as salas precisa acompanhar sua utilização planejada sem depender de registros contraditórios. Este é um problema didático simulado, não relato sobre uma unidade da Fatec.

Desenvolver um produto que permita consultar as salas e seus horários disponíveis, registrar uma reserva de forma consistente, consultar e cancelar as próprias reservas e permitir ao responsável pelas salas acompanhar as reservas existentes. O resultado esperado é que participantes consigam distinguir disponibilidade real de uma intenção de reservar, e que o sistema preserve as regras mesmo em solicitações inválidas ou concorrentes.

## 2. Stakeholders e objetivos

| Stakeholder simulado | Necessidade | Participação no projeto |
|---|---|---|
| Estudante solicitante | Saber o que pode reservar, realizar/cancelar a própria reserva, consultar seu resultado | Validar fluxos e linguagem; relatar ambiguidades e casos de uso |
| Responsável pelas salas | Visualizar ocupação planejada e identificar disponibilidade sem dados contraditórios | Confirmar regras de disponibilidade, horários, situações excepcionais e informações necessárias à operação |
| Responsável pela instituição (simulado) | Serviço demonstrável, acessível e controlado, sem exposição de dados ou dependência de produção | Validar restrições de uso e resultados de negócio |
| Equipe de desenvolvimento | Construir e manter um produto demonstrável, rastreável e compreendido pelos membros | Elicitar, especificar, modelar, implementar, verificar e apresentar evidências |
| Professor | Viabilizar o aprendizado de Engenharia de Software II e assegurar o escopo e as políticas acadêmicas | Representar ou delegar stakeholders simulados, deliberar sobre dúvidas/mudanças materiais e revisar marcos |

Stakeholders são papéis simulados; nenhuma entrevista com estudantes reais, coleta de dados ou integração com campus é exigida. O professor pode atuar como interlocutor único ou autorizar representação em sala. As respostas sobre regras não definidas devem ser registradas como decisões de elicitação, não inventadas pelo agente ou pela equipe em silêncio.

### Objetivos observáveis do produto

- Usuário identifica uma opção de horário e obtém uma resposta clara à tentativa de reserva.
- Reservas incompatíveis para o mesmo recurso e intervalo não coexistem como confirmadas.
- Cancelamento legítimo atualiza a disponibilidade de acordo com a intenção aprovada e preserva a rastreabilidade da operação.
- Informações necessárias ficam acessíveis aos papéis autorizados e indisponíveis a quem não tem permissão.
- A aplicação pode ser demonstrada e verificada a partir de ambiente de teste autorizado, com dados sintéticos, sem serviços comerciais obrigatórios.

## 3. Fronteira do produto mínimo (MVP)

O problema tem somente **um tipo de recurso: sala de estudo indivisível**; uma unidade de tempo reservável é um horário de duração fixa e previamente configurado, não uma duração arbitrária. O catálogo de salas e horários iniciais pode ser pré-configurado com dados fictícios; não é necessário construir cadastro administrativo completo. Cada reserva refere-se a uma sala, um horário e um solicitante fictício. A noção de ocupação aqui é reserva planejada, não monitoramento de presença ou acesso físico.

Os IDs CAP identificam capacidades públicas do enunciado, **não** substituem requisitos REQ, critérios AC nem tarefas definidos por cada equipe. A equipe investiga regras detalhadas, obtém confirmação G1 e decompõe seu trabalho. As fronteiras e resultados abaixo são comuns a todas as equipes e devem ser demonstráveis até M3.

| ID | Capacidade mínima | Resultado público a verificar |
|---|---|---|
| CAP-01 | Consultar catálogo e disponibilidade | Em cenário sintético com salas e horários válidos, solicitante distingue opções livres e ocupadas; consultas inválidas são tratadas sem apresentar disponibilidade enganosa. |
| CAP-02 | Solicitar e confirmar reserva | Uma solicitação válida e elegível para horário livre deve resultar em reserva confirmada na ausência de solicitação concorrente; para a mesma sala e horário, no máximo uma reserva fica confirmada, inclusive se pedidos competirem. Uma recusa informa o resultado sem criar reserva ativa indevida. |
| CAP-03 | Consultar as próprias reservas e cancelar | Solicitante identifica suas próprias reservas e pode cancelar uma reserva elegível; o cancelamento aceito altera a disponibilidade conforme regra validada. Cancelamento inválido ou não autorizado não modifica a reserva. |
| CAP-04 | Acompanhar ocupação pelo responsável | Responsável autorizado consulta a ocupação planejada das salas e horários; pessoas sem permissão não acessam a consulta restrita, nem dados de outras pessoas por meio de operação ou consulta indevida. |

As capacidades definem o comportamento pretendido, não prescrevem telas, entidades, esquema de persistência, API, algoritmo de concorrência, estados internos ou casos de teste completos. Exibir uma mensagem por si só não comprova a invariável de exclusividade: demonstrar, em estado verificável, que duas intenções incompatíveis não se tornam reservas simultaneamente confirmadas. As equipes definem dados de teste positivos, negativos e limites, inclusive tentativa concorrente em ambiente sintético controlado, e registram o procedimento/resultado na revisão testada.

### Regras transversais e decisões a negociar

- Horários são pré-configurados, discretos e não sobrepostos para a mesma sala; usar uma referência temporal comum e uma janela de operação restrita. A granularidade exata, datas e horários de funcionamento serão explicitados e validados na elicitação. Não modelar calendário recorrente nem fuso horário múltiplo no MVP.
- Deve existir separação demonstrável entre solicitante e responsável; operações restritas exigem controle de autorização efetivo no produto de demonstração, não apenas ocultação de botões. Utilizar identidades fictícias e mecanismo de identidade restrito ao ambiente de teste, explicitando limitações; não integrar credenciais acadêmicas reais nem prometer autenticação de produção.
- O produto deve manter os registros de reservas de forma persistente entre encerramento e reinício da aplicação de demonstração; não exigir serviço externo de dados. O mecanismo é decisão da equipe.
- Respostas claras a solicitações recusadas; não revelar dados de outro solicitante na consulta pública de disponibilidade. Falhas não devem ser apresentadas como sucesso.
- A equipe explicita regras ainda abertas ao stakeholder: condições de elegibilidade temporal para reserva/cancelamento, critérios de exibição, consistência das consultas e limites de uso. Registrar hipótese, decisão, justificativa e critérios observáveis. Não inventar restrição de negócio que conflite com as capacidades públicas. Se uma regra afetar a fronteira acordada, professor decide.

Qualidade: escolher critérios observáveis de integridade, autorização, persistência, usabilidade e reprodução da execução; definir métricas/condições proporcionais ao ambiente de teste, sem alegar desempenho, acessibilidade ou segurança de produção não avaliados. Os comportamentos públicos são piso de escopo, não uma suite de testes nem rubrica.

## 4. Fora do escopo

Pagamentos, cobrança, lista de espera, aprovação de reservas por terceiros, notificações externas, integração com sistemas acadêmicos, SSO institucional, hardware/controle de acesso físico, calendário externo, reservas recorrentes, múltiplos campi, salas parcialmente compartilháveis, reservas com capacidade de vários grupos simultâneos, gestão completa de recursos/usuários, aplicativos multiplataforma obrigatórios e implantação em produção real. Não exigir dashboard analítico, inteligência artificial incorporada ao produto, app nativo, microsserviços, arquitetura distribuída ou serviço de nuvem pago.

A restrição de papéis e persistência do MVP permanece obrigatória; simplificar o ambiente não autoriza simular a implementação desses comportamentos como se fossem reais. Extensões opcionais só depois do piso entregável e de autorização docente registrada com análise de impacto. Nenhuma extensão substitui as capacidades CAP-01 a CAP-04.

## 5. O que as equipes devem descobrir e produzir

1. Visão própria e validação da necessidade; entrevistas/simulação, comparação de processos, hipóteses e escopo.
2. Especificação versionada com REQ e AC próprios; BPMN do processo de negócio e UML nas visões estrutural, comportamental e de interação; rastreabilidade entre suas escolhas e as capacidades CAP.
3. Decisões arquiteturais, justificativa de padrão ou rejeição fundamentada, contratos quando aplicáveis, estratégia de teste e backlog com TASK/Issue.
4. Produto executável da própria equipe, com histórico de PRs, testes positivos/negativos e regressão, evidências por SHA, revisão humana independente e registro proporcional de uso de IA ou execução manual.
5. Evolução funcional autorizada e manutenção corretiva em ciclo posterior, pipeline, instruções de operação/implantação e reversão em ambiente autorizado, documentação, demonstração e defesa técnica individual.

O [processo EDU-005](../methodology/development-lifecycle.md) determina autorizações, evidências e responsabilidades do trabalho; [marcos](milestones.md) determinam quando apresentar resultados e [viabilidade](feasibility.md) orienta decisões de ambiente/tecnologia. O professor não fornece solução, requisitos detalhados prontos, diagramas resolvidos, código, arquitetura escolhida, conjunto final de testes nem gabarito.

## 6. Evolução e divulgação

O MVP preserva uma única linha de produto. A partir de M3, será negociada uma evolução funcional limitada e tratada separadamente uma correção de defeito demonstrável, conforme [gestão de mudanças](../methodology/change-management.md). O teor, momento de divulgação dentro da atividade e instruções avaliativas específicas de eventual mudança-surpresa são reservados ao professor; este texto não os define nem antecipa. Uma evolução ordinária aprovada e comunicada à equipe pode ser registrada em seu ambiente autorizado quando for liberada.

Não publicar dados pessoais, registros de campus real, credenciais, gabaritos ou mudanças-surpresa em arquivos, histórico Git, Issues/PRs ou contexto de agente. Usar apenas dados fictícios e escopo autorizado. Consultar a [política editorial](../governance/editorial-policy.md) e a [política de IA](../course/ai-usage-policy.md).
