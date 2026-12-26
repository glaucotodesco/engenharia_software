# Auditoria de encerramento — EDU-015

**Data de referência:** 26/12/2026. **Issue:** [#14](https://github.com/glaucotodesco/engenharia_software/issues/14). **Baseline examinada:** [27718c4bc66691a24f5763433709ec8563f78d28](https://github.com/glaucotodesco/engenharia_software/commit/27718c4bc66691a24f5763433709ec8563f78d28) (EDU-014). 136 arquivos rastreados, comparados por hash com a árvore remota. Escopo: material público e processo editorial, não o produto de estudante. Auditoria assistida por IA, não revisão humana independente.

Este relatório registra resultados da auditoria original, não uma nova auditoria de uma oferta. Na EDU-016, o texto corrente passou a ter identidade neutra; as fontes institucionais originais permanecem acessíveis na revisão histórica, sem alteração das evidências.

## Checklist preenchido

| Item | Resultado | Evidência e limite |
|---|---|---|
| Dependências e autorização | Conforme | Issues 1–13 encerradas; PRs 15–27 e 29 integrados em main, PR 28 somente no piloto. Aprovação de #22 e autorização excepcional de merges após validações registrada no [roadmap](roadmap.md); autorização adicional para Pages/release, 26/12/2026. |
| Identificação curricular | Conforme na referência geral | Registro original de fontes oficiais consultadas em EDU-003, preservado na baseline histórica indicada acima. A [ementa pedagógica comum](../course/syllabus.md) mantém o núcleo de conteúdos e requisitos de apoio; não comprova equivalência à oferta de uma turma. |
| Cobertura curricular | Conforme estruturalmente | [Matriz](../course/curriculum-mapping.md), 9/9 IDs B e 7/7 OA em 15 linhas; teste compara IDs de cada roteiro. Evidência observável por encontro; SDD/IA são extensão didática. Não mede aprendizado efetivo. |
| Cronograma | Conforme | [Cronograma](../course/schedule.md), 15 blocos, 40+40=80 aulas; 15 roteiros e 15 materiais, alocações correspondentes. Não equivale a 15 semanas fixas. |
| Projeto incremental | Conforme documentalmente | [Enunciado](../project/brief.md): CAP-01 a CAP-04 no mesmo produto; [marcos](../project/milestones.md) M1/03, M2/06, M3/10, M4/13, M5/15. Não há implementação da solução. |
| Processo e portabilidade | Conforme documentalmente | [Modelo](../methodology/reference-model.md), [processo](../methodology/development-lifecycle.md), G1/G2/G3, DoR/DoD e revisão humana; [21 templates](../templates/README.md), [6 Skills + 1 editorial](../skills/README.md), quatro adaptadores verificáveis; alternativa manual explícita. Não simula o comportamento de provedores nem proteção da plataforma. |
| Avaliação | Conforme na referência geral | [Avaliação](../assessment/README.md), 24 critérios coletivos iguais aos marcos, 5 × 3 dimensões individuais; pesos 100% dentro de cada instrumento e 60%/40% na média; consultas institucionais registradas na baseline histórica; [orientação atual de adaptação](../assessment/institutional-rules.md). Não equivale a lançamento prático ou validação local atual. |
| Referências | Conforme documentalmente | [Catálogo](../references/README.md), [EDU-004](../references/edu-004.md), [EDU-007](../references/edu-007.md), [EDU-011](../references/edu-011.md), dez capítulos. Registro de proveniência, tipo de evidência, limites de acesso e não confusão entre norma/proposta; sem afirmar nova leitura de todas as fontes externas. |
| Materiais e disponibilidade | Conforme estruturalmente | 15 materiais com demonstração original, laboratório do mesmo produto, atividade e critérios, links à teoria, rubricas e modelos; exemplo em domínio distinto, sem solução pronta ou nota adicional. |
| Template de equipe | Conforme estruturalmente | [Guia](../project/team-template.md), init/check e testes; evidências de piloto no [PR 27](https://github.com/glaucotodesco/engenharia_software/pull/27) e [PR 28](https://github.com/glaucotodesco/engenharia_software/pull/28), fora da main. Não afirma proteção institucional ativa. |
| Privacidade e publicação | Conforme no escopo revisado | Inventário de arquivos, inspeção de domínios/exemplos, classificação [editorial](editorial-policy.md) e [uso de IA](../course/ai-usage-policy.md); sem dados de aluno, credenciais ou gabarito identificado no escopo público. Não é garantia de ausência de vulnerabilidade nem varredura da história inteira. |
| Portal EDU-014 | Publicado e validado | [URL](https://glaucotodesco.github.io/engenharia_software/), índice dos 15 encontros e material 07, SHA exibido 27718c4; 112 HTML, 819 links de origem, 2.174 links/âncoras locais, build 114 arquivos verificado por hash. CI main [52002304885](https://github.com/glaucotodesco/engenharia_software/actions/runs/52002304885) verde. Detalhes na [Issue 13](https://github.com/glaucotodesco/engenharia_software/issues/13). Não certifica WCAG nem configurações administrativas. |
| Consistência editorial | Achado tratado nesta proposta | [Issue 30](https://github.com/glaucotodesco/engenharia_software/issues/30): status temporal obsoleto de ementa, materiais e portal. Corrigir nos documentos, validar diff e pós-merge. |
| Oferta local | Condição futura | [Issue 31](https://github.com/glaucotodesco/engenharia_software/issues/31): currículo/calendário/regras locais, licença, ensaio com agentes e acessibilidade. Não é bloqueio da referência geral autorizada. |
| Release acadêmica | A confirmar depois da integração | [Notas v1.0.0](releases/v1.0.0.md); validar CI no SHA integrado, atualizar portal e verificar URL/SHA, criar release/tag somente após autorização. Registrar evidência real em Issue/PR, sem declarar sucesso antecipado. |

## Validação reproduzível e decisão

Na raiz da revisão proposta/integrada:

```bash
python3 tools/agent_adapters.py --check
python3 tools/skill_bundle.py --check
python3 -m unittest discover -s tests -v
python3 tools/build_portal.py --dest ../auditoria-portal --revision "$(git rev-parse HEAD)"
python3 tools/check_portal.py ../auditoria-portal
```

Os novos testes comparam IDs por encontro, carga e marcos entre as fontes e rubricas, quatro CAP e catálogos. A CI adiciona build duplo determinístico. Números e conclusão efetivos da revisão candidata e integrada devem constar no PR e Issue, inclusive falha/não execução. A revisão estrutural não comprova eficácia pedagógica, qualidade da execução de todas as equipes, atualização permanente de links externos ou conformidade institucional. Não foram identificados impeditivos acadêmicos críticos para a referência geral no escopo examinado; a publicação da release exige confirmação tecnológica real e não é dispensada.

## Procedimento de publicação v1.0.0

O professor autorizou a publicação. A automação versionada [release-academic.yml](../.github/workflows/release-academic.yml) é específica desta versão, sem execução de código de PR e sem segredos personalizados: somente o evento de criação da branch `release/v1.0.0` (ou execução manual nessa branch), no repositório e SHA válidos, após CI main bem-sucedida e URL do portal com esse SHA. A permissão de escrita de conteúdo é limitada ao job de release, necessária para criar a tag/release, sem alterar proteção ou main. Inexistência de tag/release concorrente exigida; não sobrescrever as existentes. Verificar release publicada (não draft), tag e SHA pelo GitHub. Para futuras versões, propor novo procedimento/autorização por PR. Falha ou indisponibilidade: registrar, manter Issue aberta e solicitar publicação autorizada em vez de simular sucesso.
