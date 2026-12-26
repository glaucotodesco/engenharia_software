# Plano de ensino — proposta EDU-003 para revisão docente

**Disciplina:** Engenharia de Software II. **Escopo:** núcleo pedagógico comum, independente de instituição, curso, modalidade ou turma específica. **Carga de referência:** 80 aulas (40 sala + 40 laboratório), adaptável à carga oficial confirmada da oferta. Unidade, turma, etapa, currículo aplicável, duração e calendário a confirmar no [guia de oferta](syllabus.md#validação-por-oferta). Não é um plano institucional aprovado. Os pesos são uma proposta, não uma regra universal.

## Objetivo geral

Aplicar e justificar técnicas de engenharia de software e modelagem de sistemas no contexto de um único projeto incremental, desde análise do negócio e requisitos até projeto, verificação, implantação autorizada e evolução, utilizando SDD e agentes de IA como instrumentos didáticos subordinados a especificações, evidências e decisões humanas.

## Resultados de aprendizagem e verificação

| ID | Ao final, o aluno deverá ser capaz de | Evidência |
|---|---|---|
| OA-01 | Comparar modelos de processo (espiral, prototipagem, métodos ágeis) e justificar uma abordagem de desenvolvimento para o contexto de negócio | Relatório breve, plano incremental e justificativa de processo |
| OA-02 | Identificar problema, stakeholders, eliciar, analisar, classificar e gerir requisitos funcionais e não funcionais com critérios verificáveis | Especificação e matriz rastreável, registro de validação e alteração |
| OA-03 | Representar processo de negócio por BPMN e sistemas por UML estrutural, comportamental e de interação; relacionar modelos a requisitos | Modelos distintos consistentes e explicação da relação com os requisitos |
| OA-04 | Propor arquitetura, avaliar padrões de projeto, definir contratos, documentar decisões e decompor tarefas com DoD verificável | ADR, contratos aplicáveis, backlog, rastreabilidade e documentação |
| OA-05 | Criar, revisar e validar incrementos com base em especificações, testes positivos/negativos, revisão de pares e evidências | PR, testes/revisão e incremento executável |
| OA-06 | Planejar implantação autorizada, evoluir funcionalidades e reproduzir/corrigir defeitos com regressão e análise de impacto | Pipeline, plano de implantação/rollback, mudança versionada e teste de regressão |
| OA-07 | Defender tecnicamente decisões, contribuição individual, qualidade, segurança e limites da IA, sem dependência de fornecedor | Demonstração, defesa individual, registros sanitizados e retrospectiva |

A [matriz de rastreabilidade curricular](curriculum-mapping.md) vincula todos os objetivos ao núcleo pedagógico (grupo B) e aos 15 encontros. OA-01/03/04/05/06 asseguram cobertura de modelagem, processo, testes, implantação e manutenção; OA-02 utiliza a engenharia de requisitos como base para especificar o projeto e OA-07 é um complemento pedagógico. O grupo A complementa a formação em requisitos. Não substituir UML e BPMN pelo uso de uma ferramenta de IA.

### Competências propostas

O núcleo didático preserva três competências de referência, aqui sintetizadas para demonstrar como o projeto as torna observáveis:

| Competência de referência (síntese) | Objetivos e evidências |
|---|---|
| Solucionar problemas complexos com conhecimentos computacionais | OA-01, OA-04 e OA-05: justificar decisões, decompor problemas e validar incrementos executáveis |
| Analisar necessidades organizacionais e comunicar processos | OA-02 e OA-03: stakeholders, requisitos, BPMN e explicação dos modelos |
| Produzir artefatos de sistemas multiplataformas com fundamentos de engenharia de software | OA-03, OA-04, OA-05 e OA-06: modelos, arquitetura, contratos, incremento, testes e manutenção; tecnologia/plataformas conforme escopo aprovado na EDU-006 |

A rastreabilidade não exige que o projeto implemente várias plataformas sem justificativa, nem substitui a verificação individual de aprendizagem.

## Estratégia pedagógica

- Aprendizagem baseada em projetos e problemas: uma equipe, um produto ao longo de todo o percurso; domínio e escopo aprovados na EDU-006.
- Cada encontro combina fundamentação conceitual, demonstração do professor em domínio distinto do avaliado, atividade de laboratório, revisão e evidência rastreável.
- Métodos ágeis e iteração com critérios definidos; comparar espiral/prototipagem, não apresentar SDD como substituto de processos clássicos.
- Especificação, modelos, decisões e critérios de aceitação precedem incrementos apropriados; testes e documentação acompanham o ciclo.
- IA opcional e independente de fornecedor, com responsabilidade humana conforme [política de uso de IA](ai-usage-policy.md); oferecer procedimento de execução manual equivalente.
- Atividades colaborativas, avaliação formativa, revisão por pares, feedback e retomada em cada marco. Dados e exemplos sintéticos.

## Organização das atividades

O [cronograma de 15 encontros](schedule.md) agrupa os conteúdos e define entregas observáveis; os cinco [marcos](../project/milestones.md) permanecem nos encontros 3, 6, 10, 13 e 15. O plano não fixa calendário, horários ou tecnologia. Os [roteiros detalhados](../lessons/README.md), a [regra de alocação física](delivery-planning.md), os materiais da EDU-012 e as rubricas da EDU-010 compõem a referência.

## Avaliação proposta

Avaliar aprendizagem individual e resultados de equipe. Prever pelo menos duas oportunidades de avaliação distinta, como verificação individual de conceitos/modelos e avaliação de artefatos incrementais com defesa individual; não transformar a quantidade de commits, linhas ou uso de IA em nota. Testes, modelos, matriz de rastreabilidade, revisões e defesa são evidências de competência. Os cinco marcos são checkpoints formativos, não uma fórmula de média.

A forma de aferição deve ser definida conforme as regras da oferta e divulgada no início do período letivo. Frequência é apurada nas atividades programadas, não por commits ou presença em chat/agente. Confirmar escala, média, frequência, recuperação, exames se aplicáveis, prazos e registro com a instituição. As [diretrizes de avaliação](../assessment/README.md) apresentam a proposta pedagógica; o [checklist institucional](../assessment/institutional-rules.md) orienta a adaptação.

## Bibliografia e recursos

Usar como ponto de partida a [bibliografia de referência](syllabus.md#bibliografia-de-referência). A instituição deve confirmar bibliografia aplicável e disponibilidade; referências científicas e técnicas complementares de SDD e agentes estão no [catálogo](../references/README.md). Repositório GitHub, ferramenta de modelagem, ambiente de desenvolvimento e testes e opção manual para agentes; não impor assinatura paga. Implantação somente em ambientes autorizados.

## Pendências de homologação

- Antes da oferta real, confirmar instituição, curso, modalidade, unidade/turma, currículo ou plano de curso vigente, código (quando aplicável), etapa e carga efetiva.
- Antes da oferta real, aprovação do calendário e alocação da carga oficial, comparada ao planejamento de 80 aulas, duração de cada aula e laboratório; cronograma físico deve ser compatível com 15 encontros pedagógicos.
- Confirmação das normas e bibliografia da oferta; domínio e perfil tecnológico de referência aprovados na EDU-006, stack justificável pelas equipes.
- Revisão e aprovação docente da versão exata do PR; aprovação institucional do plano de ensino conforme procedimento da unidade (distinta do aceite GitHub).

Nenhum destes itens autoriza divulgação de dados de estudantes ou conteúdo avaliativo reservado.
