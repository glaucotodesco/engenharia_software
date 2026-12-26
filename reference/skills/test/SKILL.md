---
name: test
description: Planejar e executar verificações rastreáveis com resultados honestos.
---

# Planejar e executar verificações rastreáveis com resultados honestos.

## Entrada

SHA candidato, REQ/AC, TEST existentes, ambiente e dados fictícios autorizados. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Mapear AC a TEST, conferir ambiente e revisão; distinguir teste planejado de executado.
2. Selecionar positivos, negativos, limites e regressão; verificar oráculo independente da implementação.
3. Executar procedimento reproduzível; registrar esperado, observado, comando, ambiente, revisão e status real.
4. Se falhar, preservar evidência sanitizada e abrir BUG/impedimento; não reescrever o AC ou descartar falha.
5. Atualizar matriz e indicar cobertura/lacunas; encaminhar para revisão G3, sem aprová-la.

## Saída

TEST/RUN, matriz e falhas/lacunas; PASSOU, FALHOU, NAO_EXECUTADO ou NAO_APLICAVEL justificado.

## Verificação

Teste indisponível não é PASSOU; teste negativo falhou: bloquear aceitação afetada.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
