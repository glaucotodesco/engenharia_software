---
name: implement
description: Construir alteração rastreável em branch, limitada à tarefa autorizada.
---

# Construir alteração rastreável em branch, limitada à tarefa autorizada.

## Entrada

TASK PRONTA, G1/G2, SHA-base, AC, contratos e permissões confirmadas. A execução pode ser humana ou assistida. Leia AGENTS.md, políticas referenciadas, metodologia/definition-of-done.md e templates/README.md a partir da raiz do projeto. Confirme revisão, tarefa e limites.

## Procedimento

1. Confirmar branch, estado/autorizações e comandos seguros; sem G2 não editar produto.
2. Explicar plano curto, arquivos e verificações; implementar menor fatia consistente com contratos e intenção.
3. Escrever testes relacionados aos AC; executar apenas comandos autorizados, com dados fictícios e ambiente isolado.
4. Inspecionar diff, efeitos não previstos e desvios; se regra mudou, interromper a parte afetada e abrir CHG.
5. Registrar commits, TEST/RUN reais, limitações, participação de IA e referências; preparar PR sem autoaprovação.

## Saída

Diff, commits, TEST/RUN, PR candidato e documentação pertinente.

## Verificação

Mudança de comportamento fora do AC: parar e propor CHG; ausência de terminal: produzir diff proposto e rotular NAO_EXECUTADO.

## Limites

Não ampliar permissões, enviar material reservado a serviços externos, modificar regras sem decisão, inventar evidência ou efetuar merge/release sem autoridade. A pessoa responsável confere saídas; resolver conflitos pelo protocolo canônico. Registre revisão do procedimento, ambiente, verificações efetuadas e não efetuadas.
