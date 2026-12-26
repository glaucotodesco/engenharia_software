# T08 — Integração contínua, entrega e implantação

**Objetivos:** projetar verificação automatizada, identificar revisão executada e planejar recuperação (OA-05, OA-06).

## Conceitos

Integração contínua integra mudanças pequenas com frequência e feedback automatizado de build/teste. Uma execução deve indicar commit, ambiente, comando, entradas, resultado e falhas. Pipeline é automação de passos, não sinônimo de CI bem praticada. Entrega contínua mantém candidato em condição de ser implantado; implantação contínua automatiza ida ao ambiente quando condições satisfeitas. Nesta disciplina implantação requer ambiente e autorização; não se introduz produção real.

Build reproduzível depende de versão de código, ferramentas e dependências, e configuração documentada. Separar configuração de segredo; use dados sintéticos, permissões mínimas, não exponha credenciais. Checks que falham não devem ser ignorados. Artefato versionado ou SHA conecta execução ao release. Rollback/restauração requer planejar estado e compatibilidade; reverter código talvez não reverta dados, por isso simular recuperação com backup/snapshot autorizado.

## Exemplo original

Catálogo de materiais: pipeline roda validador e teste de busca em ambiente fictício. Um teste falha por mudança de formato; candidato não recebe autorização. Revisão anterior conhecida pode ser retomada via procedimento documentado, desde que dados sejam compatíveis. Confirme comportamento e estado restaurado, não apenas comando sem erro.

## Aplicação e limites

Automação pode sofrer falhas de ambiente, relógio, dependências e permissão. Registre limitações e diagnóstico, sem simular pipeline verde. Consulte [template de release](../templates/release.md) e [DoD](../methodology/definition-of-done.md). Nenhum serviço cloud ou implantação comercial é exigido.

## Exercício

Desenhe pipeline para um utilitário fictício de conversão de unidades: checkout, versão, teste, empacotamento, evidência, possível implantação isolada e rollback. Indique quem pode autorizar cada etapa.

**Fontes:** [R04-01](../references/edu-004.md); [R11-01, 04, 06](../references/edu-011.md).
