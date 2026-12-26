---
name: review
description: Inspecionar revisão exata e preparar decisão humana independente.
---

# Inspecionar revisão exata e preparar decisão humana independente.

## Entrada

PR, SHA-base/head, TASK, SPEC/AC, TEST/RUN e DoD pré-merge. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Confirmar escopo, G1/G2 e SHA; identificar se há mudança de intenção ou de permissão.
2. Inspecionar diff, contratos, casos de falha, riscos, testes, rastreabilidade e privacidade.
3. Reexecutar verificações pertinentes autorizadas ou declarar não executadas; não confiar em resumo do autor como prova.
4. Registrar achado com gravidade, AC, caminho, evidência e ação; conferir revisor humano distinto de autor/coautor.
5. Encaminhar relatório para G3; mudanças no head exigem revalidação; não aprovar ou integrar em nome de pessoa.

## Saída

Relatório, critérios/achados, status de checks, limites e pedido de decisão G3.

## Verificação

Head alterado invalida revisão anterior; sem revisor elegível, manter EM_REVISAO.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
