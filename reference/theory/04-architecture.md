# T04 — Arquitetura, design, padrões e contratos

**Objetivos:** justificar alternativas de arquitetura e padrões, definir contratos observáveis e documentar compromissos (OA-03, OA-04).

## Conceitos

Arquitetura organiza componentes, relações, fronteiras e decisões significativas; design detalha como responsabilidades se concretizam. Modularidade, coesão e acoplamento orientam alterações: uma responsabilidade coesa facilita compreender impacto, dependências explícitas reduzem surpresas. Toda escolha tem trade-offs (simplicidade, integridade, custo, operação e evolução). Uma camada ou serviço adicional precisa justificar seu custo.

Padrão de projeto é solução recorrente contextualizada, não código universal nem objetivo de contagem. Strategy permite variar uma política por composição; Adapter traduz interfaces incompatíveis; Repository pode isolar acesso persistente quando isso reduz dependência, mas não é obrigatório em todo programa. Escolha por problema e forças, comparação com alternativa simples e consequências. Não chamar organização em camadas de implementação automaticamente correta.

Contrato descreve entradas, saídas, pré-condições, pós-condições, erros e invariantes pertinentes; a interface é apenas parte do contrato. Uma API deve comunicar falhas e validar limites. ADR registra contexto, alternativas, decisão, justificativa, consequência e revisão; permanece histórico mesmo se substituído.

## Exemplo original

Em um inventário de materiais de oficina, uma regra de classificação varia por tipo de material. Alternativas: função simples, estratégia configurável, serviço externo. Para poucas regras estáveis, a função pode reduzir complexidade; se regras variam independentemente, composição pode justificar Strategy. O contrato de classificação declara entrada inválida e resultado esperado; teste de contrato protege consumidores sem impor implementação.

## Aplicação e limites

Vincule arquitetura ao problema, qualidades e modelos. Analise riscos de concorrência, autorização e persistência proporcionalmente; ADR e desenho não substituem evidência de execução. Não supor que microserviços ou framework pago sejam necessários. Use [arquitetura](../templates/architecture.md), [contrato](../templates/contract.md) e [ADR](../templates/adr.md).

## Exercício

Compare duas arquiteturas possíveis para controle fictício de estoque de tintas. Registre dois critérios, um risco, um contrato com erro explícito e a decisão de adotar ou rejeitar um padrão.

**Fontes:** [R04-01, 02](../references/edu-004.md); [R11-02](../references/edu-011.md).
