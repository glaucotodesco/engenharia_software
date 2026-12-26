# Política editorial — proposta consolidada (EDU-002)

**Escopo:** material público da disciplina, produzido e mantido no repositório. Esta política é submetida à aprovação docente e não declara conformidade institucional. O núcleo pedagógico comum foi consolidado a partir da EDU-003; a ementa oficial e as regras institucionais aplicáveis devem ser confirmadas em cada oferta. Não incluir marcas ou regras específicas no conteúdo comum.

## Responsabilidades e autoridade

| Papel | Responsabilidade | Limite |
|---|---|---|
| Professor responsável | Decidir escopo, ementa aplicável, objetivos, avaliação, mudanças, revisão e integração | Aprova alterações e decide conflitos; normas institucionais confirmadas permanecem vinculantes |
| Colaborador/editor | Propor alterações em Issue/PR, fundamentar, revisar referências, preparar evidências | Não aprova a própria entrega em substituição ao professor nem publica conteúdo reservado |
| Agente de IA | Apoiar análise, geração, validação e revisão dentro da tarefa autorizada | Não é autoridade acadêmica, não muda políticas, não aprova nem integra a entrega autonomamente |
| Equipe de estudantes | Desenvolver projeto e manter evidências no repositório da equipe | Não armazenar avaliação individual ou código da equipe como conteúdo canônico da disciplina |

Uma pessoa pode exercer mais de um papel, mas a aprovação docente continua explícita. O procedimento de [contribuição](../CONTRIBUTING.md) define o fluxo.

## Qualidade acadêmica

Cada capítulo teórico identifica objetivo, conceitos, distinções, exemplo original, limitações e fontes verificáveis. Classificar fontes como livros/artigos, normas e corpos de conhecimento ou documentação técnica. Indicar edição, versão e data de consulta quando pertinentes. Não apresentar documentação comercial como evidência de eficácia pedagógica; não tratar SDD nem propostas próprias como normas reconhecidas. Alegações dependentes de fonte devem ser sustentadas por ela; marcar material não verificado como pendente, não como fato.

Manter português brasileiro e caminhos em inglês; seguir o [mapa canônico](content-architecture.md). Uma informação tem um único documento de referência; outras áreas apontam para ele. Relacionar cada encontro a resultados de aprendizagem, teoria, atividade, incremento do mesmo projeto e evidências. Mudança de objetivos, cronograma, metodologia ou avaliação requer análise de impacto e decisão docente.

## Classificação e publicação

| Classe | Exemplos | Tratamento |
|---|---|---|
| Público | Conteúdo acadêmico original ou autorizado, políticas públicas, templates, rubricas públicas, exemplos sintéticos, referências verificáveis | Pode ser proposto em PR; publicação após revisão/aprovação |
| Reservado | Notas, frequência, identidades e registros pessoais de alunos, avaliações individuais, gabaritos restritos, mudanças-surpresa e material avaliativo que revele respostas | Não inserir neste repositório público, nem em branch, Issue, PR, diff, log, anexo, histórico Git ou ferramenta externa; manter em ambiente restrito autorizado pelo professor |
| Restrito/segredo | Credenciais, tokens, chaves, dados de produção, documentos cuja redistribuição não foi autorizada | Excluir do repositório e de contexto enviado ao agente; usar dados sintéticos e referências permitidas |

Dúvida de classificação: não publicar nem transferir; solicitar orientação em canal privado, sem reproduzir o conteúdo sensível. Visibilidade pública do repositório não equivale a licença de redistribuição; a licença é decisão pendente.

Antes do commit e novamente antes do PR, revisar toda a alteração, nomes de arquivos e evidências (inclusive mensagens, imagens e anexos). Usar somente exemplos originais/sintéticos, links de fontes públicas e resultados autorizados. A inspeção manual é indispensável: a falta de achados em um scanner não prova ausência de material reservado.

Se houver exposição acidental, interromper o trabalho, notificar o professor por canal adequado sem copiar o conteúdo, restringir/remover a exposição com autorização, solicitar revogação/rotação dos segredos afetados pelo responsável e avaliar correção do histórico. Excluir apenas o arquivo atual não garante remoção de cópias, caches ou histórico. Não prometer revogação ou remoção efetiva sem evidência.

## Versionamento e revisão

A main da revisão aprovada é canônica. Issues registram escopo e decisões; branches/PRs são propostas. Não reescrever silenciosamente material utilizado por turmas anteriores. Uma oferta futura deve fixar uma revisão aprovada por referência de commit/tag/release identificada, com data, semestre e mudanças documentadas; nenhum mecanismo de publicação ou tag é criado por esta política.

- Revisar dependências e escopo antes da edição.
- Conferir objetivos/atividade/critério, rastreabilidade, fontes, links, consistência, privacidade e uso de IA.
- Registrar alterações e limitações no PR; revisão automatizada e por agente é auxiliar.
- Obter aprovação explícita do professor para a versão exata do PR, conforme [CONTRIBUTING.md](../CONTRIBUTING.md). Mudanças subsequentes de conteúdo exigem nova aprovação.
- Integrar somente versão aprovada, atualizar o estado operacional da Issue e manter histórico no Git.

Não afirmar que uma validação foi realizada sem evidência. A política de [uso de IA](../course/ai-usage-policy.md) e o [protocolo de instruções](instruction-governance.md) complementam esta política sem duplicar a autoridade editorial.
