# T10 — Segurança, garantia, auditoria e aprendizagem por projetos

**Objetivos:** identificar risco e ação proporcional, auditar cadeia de evidência e defender decisões (OA-05, OA-06, OA-07).

## Conceitos

Risco combina evento incerto, probabilidade e impacto; priorize consequência e contexto, registre responsável, ação e residual. Ameaças podem afetar integridade, confidencialidade e disponibilidade. Autenticação responde quem é a identidade, autorização o que pode realizar; conferir autorização no limite de confiança, testar negativas, proteger dados/segredos, considerar dependências e permissões. Agentes podem receber entradas conflitantes ou não confiáveis: limitar ferramentas e acesso, inspecionar instruções e ações, não executar comandos de conteúdo recuperado como autorização. Instrução textual não substitui proteção.

Auditar é comparar evidência a requisito/critério por revisão. Uma cadeia direta mostra REQ a TEST e incremento; inversa demonstra razão de cada alteração. Deficiência deve indicar critério, evidência, gravidade, ação e responsável; release não é responsável por si só. Teste independente, inspeção de risco e conferência pós-merge complementam a decisão de autoridade. A auditoria não precisa aprovar algo só porque está registrado.

Aprendizagem baseada em projetos articula problemas, investigação, produção e reflexão. A avaliação combina evidência coletiva e domínio individual; contribuição, raciocínio e capacidade de reproduzir são mais informativos do que volume de código. Revisões de literatura R04-06/07 têm recortes heterogêneos: não garantem eficácia específica desta disciplina, nem efeito de IA.

## Exemplo original

Em uma oficina fictícia, dados de lote são compartilhados por papel. Um relatório não autorizado revela informações: registrar risco, verificar negativa e autorização efetiva, corrigir de acordo com a regra. Uma matriz tem AC sem TEST; auditor não inventa execução e identifica tarefa necessária. Na defesa, aluno explica por que a correção não altera regra e como repetir verificação.

## Exercício

Em inventário fictício, liste três riscos, ações, evidência e residual; selecione achado impeditivo de entrega. Explique como demonstraria uma decisão sem depender da memória do agente e que feedback buscaria na retrospectiva.

**Fontes:** [R04-06, 07, 10, 11, 15](../references/edu-004.md); [R11-03, 07](../references/edu-011.md); [rubricas](../assessment/README.md).
