# T09 — Evolução de software e manutenção

**Objetivos:** distinguir necessidade nova de defeito, avaliar impacto e preservar comportamento aprovado (OA-02, OA-06).

## Conceitos

Software evolui com negócio, ambiente e qualidade. Manutenção corretiva corrige desvio em relação ao esperado vigente; mudança funcional altera comportamento esperado; adaptações tecnológicas e melhorias internas também merecem análise de risco e rastreabilidade. A distinção evita transformar falha em requisito retroativamente. Defeito requer reprodução, esperado aprovado, observado e revisão; mudança requer necessidade, alternativas, impacto, decisão e nova versão de SPEC/AC.

Analisar impacto consiste em percorrer ligações para requisitos, modelos, contratos, dados, testes, código, implantação e stakeholders. Dívida técnica é compromisso com custo/risco futuro; registrar motivação, consequência e prioridade. Refatoração busca alterar estrutura preservando comportamento; testes de regressão verificam limites pertinentes, não provam ausência de alteração semântica. Mudança pequena pode afetar consumidor ou dados persistidos.

## Exemplo original

Catálogo de sementes: filtro deveria retornar somente espécie escolhida, mas devolve outras: BUG. Solicitação de busca por duas espécies simultâneas: CHG. Para BUG reproduzir falha e verificar correção; para CHG negociar semântica de união/interseção, atualizar aceitação e contrato, passar G1/G2 e testar regressão.

## Aplicação e limites

Usar [gestão de mudança](../methodology/change-management.md), [CHG](../templates/change-request.md) e [BUG](../templates/bug-report.md), preservar histórico e decisão. A disciplina não antecipa mudanças-surpresa; exercícios usam outro domínio. Replanejar não significa dispensar marcos ou controles.

## Exercício

Classifique quatro pedidos fictícios sobre catálogo de tintas (erro de filtro, nova categoria, atualização de dependência, reorganização interna). Proponha evidência de antes/depois e análise de impacto para dois, sem misturar intenção e correção.

**Fontes:** [R04-01, 02, 04](../references/edu-004.md); [R11-01](../references/edu-011.md).
