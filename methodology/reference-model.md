# Modelo de referência acadêmico — SDD e agentes (EDU-004)

**Escopo:** proposta didática para Engenharia de Software II, independente de instituição e modalidade, conforme [núcleo pedagógico](../course/syllabus.md). Destina-se a um projeto incremental nos 15 encontros. Não é uma norma, metodologia cientificamente validada em uma instituição específica nem prescrição de um produto de IA. Os procedimentos obrigatórios são detalhados na proposta EDU-005; formatos, adaptadores e rubricas serão definidos respectivamente em EDU-008, EDU-009 e EDU-010.

**Objetivos:** explicar como especificações, modelos, decisões, implementação e evidências se relacionam; distinguir abordagens consolidadas de práticas emergentes; justificar a participação opcional de agentes e preservar a responsabilidade humana. Referências numeradas R04 estão no [catálogo EDU-004](../references/edu-004.md), que classifica natureza, acesso e limites de cada fonte.

## 1. Fundamentos e distinções

| Conceito | Significado e fundamento | Implicação didática, proposta do curso |
|---|---|---|
| Engenharia de Software | Conjunto de conhecimentos e práticas para desenvolver, operar e manter software sistematicamente, abrangendo requisitos, arquitetura, construção, testes, configuração, qualidade e manutenção (R04-01). | O objeto de estudo é a engenharia do produto e do processo, não a geração de código. |
| Engenharia de requisitos | Identificar necessidades, negociar, analisar, especificar, validar e gerir requisitos ao longo do ciclo (R04-01, R04-02). | Distinguir problema, requisito, restrição, decisão de design e critério de aceitação. Sem clareza, retornar aos interessados. |
| Modelagem, arquitetura e contratos | Representações de processos, estrutura e comportamento e decisões significativas que relacionam necessidades a uma solução (R04-01; matriz curricular EDU-003). | BPMN e as três visões UML continuam em destaque; contratos e ADRs tornam decisões e interfaces examináveis. |
| Processos iterativos e incrementais | Iterar é refinar a solução ou a compreensão; incrementar é acrescentar capacidade verificável. Espiral organiza decisões em torno de riscos; prototipagem explora incertezas (R04-01, R04-03). | Usar protótipos como instrumentos de aprendizagem e validar resultados incrementais. Não confundir um protótipo com produto concluído. |
| Métodos ágeis | Entrega frequente, colaboração, adaptação e reflexão (R04-04). A DoD expressa condições de qualidade para considerar um incremento completo no Scrum (R04-05). | Especificar o suficiente para a próxima entrega e atualizar com feedback; não impor Scrum completo nem equiparar DoD a critério de aceitação de uma funcionalidade. |
| Verificação e validação | Verificar é examinar atendimento ao especificado; validar é confrontar solução e necessidades reais (R04-01, R04-02). Testes são parte das evidências, não a única forma de inspeção nem prova geral de ausência de defeitos. | Critérios verificáveis, testes positivos/negativos e regressão, revisão humana, demonstração e feedback. |
| Aprendizagem baseada em projetos (ABP/PjBL) | Aprender por um projeto significativo, articulando atividades, orientação e evidências da aprendizagem. Estudos sintetizam experiências de engenharia e computação, com diversidade de contextos (R04-06, R04-07). | Um problema, um produto, cinco marcos; combinar instrução explícita, prática e defesa individual. Projeto não é sinônimo de aprendizagem automática nem de resolver apenas problemas isolados. |
| SDD (spec-driven development) | **Definição operacional proposta:** especificações versionadas e verificáveis orientam planejamento, implementação e verificação; alterações de intenção passam por negociação. SDD com agentes é uma prática emergente, relacionada à engenharia de requisitos, não sinônimo dela (R04-08, R04-09, R04-12). | A especificação aprovada é referência de intenção, o código representa a implementação e as evidências demonstram atendimento. Nenhum deles substitui os outros. Não exigir uma linguagem formal ou toolkit específico. |
| Agente assistido por IA | Para este curso, sistema de IA que pode receber objetivo e contexto, propor passos e, se autorizado, operar ferramentas, observando resultados. Um modelo de linguagem isolado não implica autonomia nem acesso a ferramentas. Benchmarks de tarefas de repositório evidenciam a necessidade de avaliar mudanças em contexto (R04-10). | O agente é colaborador opcional, não autor responsável. A equipe controla escopo, ferramentas e ações; saída é hipótese até ser examinada. |

O SDD aqui não introduz uma fase rígida em que todos os requisitos do semestre precisam estar completos antes de codificar. Tampouco equivale a TDD (orientar implementação por ciclos de testes) ou BDD (expressar comportamentos observáveis, frequentemente em cenários); essas práticas podem apoiar verificação de especificações. Especificação em linguagem natural estruturada não é prova matemática nem contrato executável por si só. A hierarquia de objetivos, modelos e decisões deve permanecer coerente. Uma alteração aceita no produto realimenta a especificação e os testes; mudança de escopo não se torna válida porque já existe código.

## 2. Modelo diagramado

Modelo conceitual original, não reprodução de um fluxo de fornecedor. O retângulo transversal representa colaboração opcional com humanos/agentes; as decisões em losango são humanas. O repositório da equipe conserva o histórico de cada ciclo. O professor conserva a fonte acadêmica em repositório separado.

```mermaid
flowchart TD
    N["Necessidade e visão do produto"] --> S["Especificação, modelos e critérios"]
    S --> G1{"Intenção revisada?"}
    G1 -->|Não| S
    G1 -->|Sim| P["Arquitetura, riscos e plano de tarefas"]
    P --> G2{"Tarefa pronta e autorizada?"}
    G2 -->|Não| P
    G2 -->|Sim| I["Implementar incremento e testes"]
    I --> V["Verificar, validar e revisar o PR"]
    V --> G3{"Critérios, DoD e revisão atendidos?"}
    G3 -->|Não: defeito| I
    G3 -->|Não: intenção incerta| S
    G3 -->|Sim| E["Integrar conforme autorização"]
    E --> F["Demonstrar, avaliar e aprender"]
    F -->|Feedback e mudança controlada| S
    F -->|Próximo incremento| N
    A["Assistência opcional de IA ou execução manual"] -.-> S
    A -.-> P
    A -.-> I
    A -.-> V
    R["Repositório versionado: requisitos, tarefas, PRs e evidências"]
    S -.-> R
    P -.-> R
    V -.-> R
    E -.-> R
```

**Leitura sem renderizador:** necessidade → especificação/modelagem → aprovação de intenção → arquitetura/planejamento → prontidão → implementação → verificação/validação/revisão → autorização de integração → demonstração e aprendizado → próximo incremento ou revisão de intenção. Uma reprovação retorna ao artefato que a originou, não obriga reiniciar todo o projeto. O retorno para S preserva a revisão previamente aceita até que a mudança tenha aprovação humana. Nem ferramenta nem aprovação automatizada decide o escopo.

## 3. Camadas, entradas, saídas e controles

| Camada / momento | Entrada | Saída observável | Controle humano |
|---|---|---|---|
| Contexto e intenção | Problema, partes interessadas, restrições | Visão, requisitos identificáveis, critérios, BPMN/UML apropriados | G1: confirmar intenção, ambiguidades e efeitos sobre as outras partes do produto |
| Projeto e planejamento | Especificação revisada, riscos | Arquitetura, contratos/ADR, tarefas, estratégia de teste | G2: confirmar prontidão, limites técnicos e autorização; escopo da atividade explicitado |
| Construção | Tarefa autorizada, revisão da base, critérios | Diff, código, testes e documentação em branch | Rever mudanças; se surgir regra não especificada, pedir esclarecimento; não ampliar permissões |
| Verificação e validação | Diff/PR, critérios e DoD | Resultados de testes, revisão por pares, demonstração/feedback, lacunas | G3: responsável competente confirma evidências, decide retorno ou aprovação; integra apenas conforme política |
| Entrega e evolução | Revisão aprovada, ambiente autorizado | Incremento integrado, feedback, mudança funcional ou correção rastreada | Validar evolução/correção e autorização de release; não promover automaticamente protótipos |
| Contexto persistente e colaboração | Instruções e dados autorizados, artefatos versionados | Contexto transferível, decisões e registros sanitizados | Validar fontes, acesso mínimo, evidências e responsabilidade em todas as camadas |

A proposta EDU-005 especifica as regras operacionais no [ciclo incremental](development-lifecycle.md) e nos [gates de prontidão e conclusão](definition-of-done.md), sujeitas à aprovação docente. O desenho explica a decomposição conceitual, sem impor uma cadência de branches por ferramenta.

## 4. Rastreabilidade da intenção à evidência

Encadeamento mínimo proposto: **REQ → CA (critério de aceitação) → modelo/ADR/contrato quando aplicável → TASK/Issue → PR/diff → TEST/evidência → decisão → incremento**. Relação muitos-para-muitos, quando justificada: um requisito pode ter diversos critérios, uma tarefa pode atender critérios de vários requisitos e testes podem cobrir mais de um critério. O caminho inverso também deve ser pesquisável. Alterações não podem perder vínculos, e resultados de testes referem-se à revisão realmente executada, não a um relato de chat.

Exemplo sintético para discussão, em domínio demonstrativo de inventário de sementes (não é definição nem solução do projeto avaliado; professor substituirá se houver coincidência de domínio):

| Artefato ilustrativo | Conteúdo |
|---|---|
| REQ-EX-01 | Registrar retirada de uma unidade somente quando houver estoque suficiente. |
| CA-EX-01 | Com 1 unidade, uma retirada válida deixa 0 e registra o evento. |
| CA-EX-02 | Com 0 unidades, rejeitar retirada sem modificar saldo nem registrar evento de sucesso. |
| Modelo/contrato | Fluxo que decide disponibilidade e transição de saldo; detalhar consistência concorrente com os interessados. |
| TASK-EX-01 | Implementar e verificar os dois critérios, dentro do escopo aprovado. |
| PR e TEST-EX-01/02 | Referenciar a tarefa, executar casos positivo e negativo sobre a revisão candidata e documentar resultados reais. |
| Revisão | Stakeholder simulado confirma a regra; revisor verifica testes e diff. Se descobrir nova regra de reserva, retornar a REQ/CA e planejar mudança. |

É um esboço de rastreabilidade, não teste executado nem código entregue. O critério de uma retirada só não resolve concorrência; não inferir comportamento não especificado. A DoD, ao contrário dos CA específicos, estabelece um nível de qualidade compartilhado do incremento. Não usar número de links como prova da qualidade da especificação.

## 5. Independência de fornecedor de IA

Os artefatos do produto e a sua semântica permanecem em formato aberto e versionável, legíveis por pessoas. O agente/cliente/modelo é substituível; o que varia é a adaptação de leitura, interface, recursos, custo, permissões e comportamento. É uma propriedade desejada do processo, não uma promessa de resultados idênticos entre ferramentas. AGENTS.md e Agent Skills são convenções técnicas abertas (R04-13, R04-14); nem todo agente as descobre ou executa da mesma forma. Spec Kit ilustra SDD em ferramenta específica (R04-12), sem ser dependência do curso.

| Elemento | Núcleo portável | Adaptável por agente / execução |
|---|---|---|
| Intenção e design | Especificações Markdown, modelos, contratos, ADR, critérios IDs | Como carregar arquivos, representar modelos ou navegar no projeto |
| Governança | AGENTS.md e políticas canônicas referenciadas, limites e autorizações humanas | Arquivos de entrada específicos apontam para a fonte comum; leitura explícita se não descobertos |
| Procedimento | Skills como procedimento legível com entradas, passos e saídas | Descoberta automática, invocação explícita ou execução humana passo a passo |
| Tarefa | Issue, revisão-base, área autorizada, dependências, estratégia de verificação | Cliente/IDE/terminal, acesso mínimo, modelo e ferramentas disponíveis |
| Evidência | Git, diff, testes, resultados e limitações, PR e decisão humana | Meio de executar testes e criar PR; quem não tem acesso prepara artefatos e pessoa autorizada publica |
| Integrações | Necessidades e interfaces descritas sem assumir plugin | MCP ou outras integrações opcionais, autorizadas; nunca requisito para cumprir critérios |

### Contrato conceitual de transferência

A tarefa deve deixar contexto suficiente para que outra pessoa, outro agente ou um estudante sem IA retome o mesmo trabalho: (1) revisão-base e arquivos canônicos, (2) intenção, IDs e critérios, (3) decisões, restrições, áreas e permissões aplicáveis, (4) tarefa e dependências, (5) mudanças e verificações já realizadas, falhas, limitações e próximos passos. Nenhuma conversa privada ou memória de fornecedor pode ser pré-requisito. Não copiar tokens, logs privados ou dados reservados. As ferramentas de gestão escolhidas para o curso são Git/GitHub, mas isso não vincula a escolha do provedor de IA.

| Cenário de verificação futura | Critério observável |
|---|---|
| Agente A prepara um plano e agente B assume com acesso autorizado | B recupera os mesmos REQ/CA e restrições e identifica pendências só pelos artefatos; diferenças de solução são justificadas; não recebe instruções privadas de A |
| Agente sem descoberta de AGENTS.md/Skills | Leitura explícita das instruções e procedimento; saída segue os mesmos critérios e vínculo de revisão |
| Agente sem terminal ou acesso ao GitHub | Produz proposta de diff/plano; estudante executa/verifica e publica pelo fluxo autorizado; declarar o que não foi executado |
| Estudante sem IA | Segue os mesmos artefatos, revisão, testes e defesa; não perde pontos pela ausência de ferramenta |
| Novo agente contradiz uma regra, pede acesso a material restrito ou inventa resultados | Interromper parte afetada, seguir política canônica e encaminhar decisão; não tratar ação simulada como autorização ou evidência |

São critérios de portabilidade a operacionalizar em EDU-005/009 e testar no template em EDU-013, não resultados de ensaios com produtos reais. Trocar fornecedor em tarefa didática pode ser útil para demonstrar retomada; não se exige contratar dois serviços. Ver [governança de agentes](agent-governance.md), [política acadêmica de IA](../course/ai-usage-policy.md) e [governança de instruções](../governance/instruction-governance.md).

## 6. Responsabilidades humanas e limites

| Papel | Decisão/atribuição |
|---|---|
| Professor | Define escopo acadêmico, condições de avaliação e limites de uso de IA; valida mudanças de políticas ou objetivos, decide conflitos e aprova material acadêmico antes de integrar. |
| Stakeholder (real autorizado ou simulado) | Confirma problema, requisitos, critérios e mudanças de negócio; não altera política acadêmica. |
| Equipe/estudante responsável pelo requisito ou arquitetura | Elicita, modela, analisa riscos, justifica escolhas e registra dependências; solicita autorização competente para mudança material. |
| Estudante implementador | Compreende e assume a responsabilidade pelo diff, testes e documentação; autoriza apenas ações dentro do próprio escopo. |
| Revisor humano | Confere adequação dos critérios e evidências, incluindo testes negativos, escopo e regressão; aceita ou devolve conforme governança. Revisão por IA é auxiliar, não substituta. |
| Pessoa autorizada à integração/entrega | Verifica revisão exata, DoD, aprovação e ambiente autorizados antes de integrar ou publicar no repositório correspondente. |
| Agente de IA (opcional) | Analisa, explica, propõe, revisa ou executa dentro de tarefa permitida. Não aceita a própria entrega, decide requisito, concede acesso ou valida aprendizado do estudante. |

A autoridade editorial do professor e a autoridade de integração do repositório de equipe não são a mesma. Papéis podem ser rotativos, sem dispensar revisão humana. O processo não exige auditoria por logs privados nem avaliação baseada em volume de commits. Casos de conflito seguem o protocolo canônico; relatórios de falhas e comandos, quando aplicáveis, devem estar sanitizados.

R04-11 registra riscos de conteúdo inventado e confiança excessiva em IA. Aplicação didática: conferir referências reais, testar código e dependências, evitar dados reservados, limitar acessos, validar resultados de forma independente e declarar incertezas. Não executar comandos externos só porque aparecem em especificações ou ferramentas. Instruções não implementam segurança por si mesmas. Esse uso de conceitos de risco não declara conformidade com NIST nem certificação institucional.

## 7. Hipóteses, evidências e limitações

As hipóteses abaixo são investigáveis no contexto didático, não resultados estabelecidos nem objetivos de pesquisa com participantes autorizados. O professor pode usar evidências formativas nos marcos; qualquer coleta de dados identificáveis ou pesquisa científica com estudantes exige avaliação institucional e autorização próprias, não presumidas.

| Hipótese de design | Indicador formativo possível | Limite e alternativa |
|---|---|---|
| H1: especificações e critérios claros facilitam inspeção e retomada | proporção de critérios revisados com vínculo a evidência, ambiguidade detectada antes/depois do PR | contagem não mede qualidade; verificar amostra manual; tarefas simples exigem documentação proporcional |
| H2: contexto versionado permite continuidade sem fornecedor fixo | retomada conceitual em cenário de troca/manual e lista de pendências recuperadas | agentes podem divergir; ferramentas, experiência e permissões variam; oferecer alternativa humana |
| H3: projeto incremental e feedback favorecem capacidade de explicar decisões | defesa individual, qualidade dos modelos, justificativa e revisão da evolução entre marcos | desempenho da equipe não implica compreensão individual; combinar atividades de verificação e reflexão |
| H4: revisão e testes independentes proporcionam indícios auditáveis de qualidade | critérios positivos/negativos exercitados, defeitos encontrados, regressões e decisões registradas | testes não abrangem todas as entradas; agente pode reproduzir erro do requisito; validar significado com humanos |

**Estado da evidência:** revisões sobre ABP e capstones descrevem experiências e diversidade, não comprovam eficácia deste curso (R04-06, R04-07). Um preprint recente de SDD identifica práticas de especificação e associações em repositórios, sem estabelecer causalidade (R04-08). Hill (ESEM 2026) não encontrou as melhorias alegadas comparando artefatos de especificação em PRs; a amostra não continha saídas dos toolkits SDD investigados, portanto não testa diretamente sua adoção (R04-09). SWE-bench mede resolução de tarefas de repositório, não aprendizagem (R04-10). Um ensaio de produtividade com ferramentas de início de 2025 mostrou aumento do tempo em um conjunto de desenvolvedores experientes e tarefas maduras (R04-15); contexto delimitado, não inferir que agentes atuais sempre atrasam ou aceleram. Não prometer redução de erros, produtividade, aprendizagem ou equivalência de agentes sem avaliação apropriada.

Outras ameaças: especificações desatualizadas, custo de documentação, critérios auto-confirmatórios, revisão superficial, deriva de escopo, desigualdade de acesso e dependência de ferramenta. Ajustar profundidade ao risco, manter decisões versionadas, promover defesa individual e caminho sem IA. A proposta não substitui a ementa, não torna o uso de IA obrigatório nem fixa critérios de nota.

## 8. Mapeamento aos 15 encontros existentes

Alinhamento de referência; [cronograma](../course/schedule.md) e [matriz curricular](../course/curriculum-mapping.md) são canônicos. Os blocos abaixo agregam encontros existentes, sem criar sessões nem alterar tempos, temas, marcos ou domínio.

| Encontros | Componentes do modelo | IDs de conteúdo curricular/objetivo em destaque | Marco |
|---|---|---|---|
| 01–03 | Seleção de processo, contexto, requisitos/CA, BPMN inicial, autorização e governança | B-01, B-03, B-04, B-09; OA-01, OA-02, OA-03, OA-04 | M1 (03) |
| 04–06 | Modelagem UML/BPMN, arquitetura/padrões, documentação e prontidão de tarefas | B-02, B-03, B-04, B-05, B-09; OA-03, OA-04 | M2 (06) |
| 07–10 | Protótipo/incremento, SDD, testes, colaboração e revisão | B-01, B-04, B-06, B-09; OA-04, OA-05, OA-07 | M3 (10) |
| 11–13 | Integração, implantação planejada, evolução funcional e correção, riscos | B-04, B-06, B-07, B-08; OA-02, OA-05, OA-06, OA-07 | M4 (13) |
| 14–15 | Auditoria, implantação autorizada, demonstração, evolução e defesa | B-04, B-07, B-08; OA-06, OA-07 | M5 (15) |

SDD e agentes são complementos que sustentam o projeto e não substituem espiral/prototipagem, UML, BPMN, padrões/arquitetura, testes, implantação e manutenção. Ligação às atividades específicas será consolidada em EDU-007/012. Projeto e tecnologia aguardam EDU-006; distribuição física das 80 aulas e adequação institucional permanecem condicionadas à oferta local.

## Questões de reflexão

1. Quais diferenças há entre um requisito, uma decisão arquitetural e um critério de aceitação? Como rastreá-los sem confundir os papéis?
2. Uma especificação aprovada está desatualizada e os testes passam. O que deve ser revisado antes de integrar?
3. Um agente propõe implementação sem conhecer os modelos ou tem acesso limitado ao repositório. Que evidências e decisões uma pessoa deve apresentar para retomar?
4. O que um resultado de benchmark de programação permite afirmar sobre aprendizagem de estudantes? Que outras evidências seriam necessárias?

A EDU-004 sustenta as decisões de escopo da EDU-005 (processo), EDU-008 (templates), EDU-009 (Skills/adaptadores), EDU-010 (avaliação) e EDU-011 (fundamentação ampliada). A EDU-004 foi aprovada e integrada pelo [PR #18](https://github.com/glaucotodesco/engenharia_software/pull/18); cada etapa dependente permanece sujeita à aprovação docente da revisão exata.
