---
name: audit
description: Conferir rastreabilidade e prontidão do incremento ou release sem declarar aprovação.
---

# Conferir rastreabilidade e prontidão do incremento ou release sem declarar aprovação.

## Entrada

SHA integrado, marco, matriz, PRs, RUN, riscos e autorização de entrega. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Identificar escopo, baseline e critérios M/CAP vigentes; conferir cadeia REQ→AC→TASK→PR→TEST→INC e busca inversa.
2. Comparar head revisado e integração; conferir pós-merge, pendências e autorização, sem inventar registros.
3. Reproduzir setup e verificações permitidas; inspecionar rollback previsto, riscos e limites, registrando execução real.
4. Relatar lacunas/achados com severidade, evidência, responsável e ação; abrir Issues sanitizadas e impedir liberação com falha crítica.
5. Entregar checklist e recomendação ao responsável humano; somente autoridade decide aceitação, exceção ou release.

## Saída

AUD, matriz revisada, registro de lacunas, recomendação e revisão auditada.

## Verificação

AC sem TEST: lacuna rastreável; merge sem verificação pós-merge: não CONCLUIDA.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
