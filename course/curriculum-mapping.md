# Matriz de rastreabilidade curricular — EDU-003

Proposta de cobertura dos dois perfis oficiais candidatos descritos em [syllabus.md](syllabus.md). Os IDs A-01 a A-08 e B-01 a B-09 são internos. Os objetivos OA são resultados didáticos propostos em [teaching-plan.md](teaching-plan.md). A tabela não altera o calendário institucional nem afirma qual perfil rege a turma.

| Encontro | Perfil A (conteúdo oficial quando aplicável) | Perfil B (conteúdo oficial quando aplicável) | Objetivos | Evidência observável no projeto |
|---:|---|---|---|---|
| 01 | A-01, A-03, A-04 | B-01, B-09 | OA-01, OA-02 | Visão, situação de negócio, stakeholders e comparação de processos; justificar estratégia incremental |
| 02 | A-03, A-08 | B-01, B-04, B-09 | OA-01, OA-04 | Constituição, backlog, política de mudanças e DoD; ciclo ágil, espiral e prototipagem comparados |
| 03 | A-04, A-05, A-06, A-07 | B-03, B-04 | OA-02, OA-03 | Entrevista/simulação, requisitos classificados, critérios de aceitação e BPMN inicial (M1) |
| 04 | A-02, A-07 | B-02, B-03 | OA-03 | BPMN revisado; UML estrutura/classes, comportamento (casos de uso/atividade/estado) e interação (sequência), com vínculo a requisito |
| 05 | A-06, A-07 | B-05, B-04 | OA-03, OA-04 | Arquitetura e contratos, justificativa de ao menos um padrão adequado ou rejeição fundamentada, ADR |
| 06 | A-06, A-07, A-08 | B-04, B-09 | OA-04 | Backlog, critérios, matriz requisito–modelo–tarefa–teste, DoD e plano (M2) |
| 07 | A-07, A-08 | B-01, B-04 | OA-04, OA-05 | Protótipo/incremento executável, PR e feedback rastreado; distinguir prototipagem de entrega |
| 08 | A-05, A-06, A-07 | B-06 | OA-05 | Teste positivo/negativo vinculado a critério; validação de requisito com evidência |
| 09 | A-08 | B-04, B-09 | OA-04, OA-05, OA-07 | Colaboração, iteração e revisão entre pares; alterações vinculadas a requisitos |
| 10 | A-06, A-08 | B-04, B-06 | OA-05, OA-07 | MVP, inspeção, regressão e comprovação de DoD (M3) |
| 11 | A-06, A-08 | B-06, B-07 | OA-05, OA-06 | Integração, execução automatizada e plano de implantação em ambiente autorizado |
| 12 | A-06, A-08 | B-08, B-06 | OA-02, OA-06 | Mudança funcional versionada e correção de defeito com reprodução, análise de impacto e teste de regressão |
| 13 | A-06, A-08 | B-04, B-06, B-08 | OA-05, OA-06, OA-07 | Risco, revisão de acesso, correção priorizada e release candidate (M4) |
| 14 | A-06, A-07, A-08 | B-04, B-07 | OA-06, OA-07 | Auditoria de rastreabilidade, instruções de implantação/rollback e demonstração em ambiente autorizado |
| 15 | A-01, A-07, A-08 | B-04, B-07, B-08 | OA-06, OA-07 | Release, documentação, justificativa individual, retrospectiva e registro da evolução (M5) |

## Lacunas e divergências tratadas

| Lacuna do roteiro inicial | Ajuste explícito nesta proposta |
|---|---|
| Espiral e prototipagem não nomeadas | Comparação de modelos (01–02), protótipo com feedback (07) |
| BPMN e três visões UML não explícitas | Evidências de 03–04: processo BPMN, estrutura, comportamento e interação UML |
| DoD e padrões de projeto não especificados em todos os roteiros | DoD (02, 06, 10, 14); seleção ou rejeição fundamentada de padrão (05) |
| Implantação poderia se limitar a pipeline | Plano/ambiente de implantação (11); demonstração, instruções e reversão (14) |
| Evolução e manutenção corretiva podiam se confundir | Dois fluxos verificáveis no 12: solicitação funcional e defeito reproduzido/corrigido com regressão |
| Matriz anterior exige foco forte em requisitos | Contexto, necessidades, elicitação, tipos, rastreabilidade e gestão explícitas; arquitetura e entrega como aplicação dos requisitos, não substituição |
| SDD, agentes, GitHub, CI/CD e segurança | Extensões didáticas verificáveis; não são tratadas como unidades obrigatórias expressas nas referências |
| 15 encontros não definem carga de 80 aulas | Distribuição condicional em [cronograma](schedule.md); aprovação da unidade e calendário obrigatórias |

## Critérios de verificação

- Todo ID de conteúdo dos perfis A e B aparece no mapeamento, com objetivo e evidência; a matriz é proposta de cobertura, não prova de ensino concluído.
- Preservar os 15 encontros, o mesmo produto e cinco marcos (3, 6, 10, 13, 15). Não congelar requisitos: alterações com análise e validação.
- Na EDU-007 e EDU-012, refletir estes ajustes nos roteiros, materiais e atividades detalhadas após confirmação do perfil local; não criar aulas adicionais ou mudar o domínio do projeto silenciosamente.
- Em caso de perfil A, priorizar profundidade da engenharia de requisitos sobre tópicos complementares; em B, preservar igualmente toda a modelagem e os demais itens da ementa. Revisar tempo específico e bibliografia ao selecionar unidade e matriz.
