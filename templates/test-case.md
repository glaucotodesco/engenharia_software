# TEST-[nnn] — [caso verificável]

> Modelo preenchível. Substitua os campos entre colchetes; use referências à revisão canônica da disciplina e ao repositório da equipe. Não marque como realizado o que foi apenas planejado. Consulte o [guia de templates](README.md) e os [gates EDU-005](../methodology/definition-of-done.md). Não inclua dados reservados.

- ID: `TEST-[nnn]`
- Revisão/commit: [SHA, versão ou pendente até integração]
- Issue/TASK associada: [link real]
- Responsável humano: [papel/identificador autorizado]
- SPEC/REQ/AC e revisão: [IDs/links]
- Tipo/nível: [positivo/negativo/limite/regressão/RNF; unidade/integração/contrato/sistema/aceitação/inspeção]
- Risco coberto: [efeito de falha]
- Método: [automatizado/manual/inspeção documental]

## Plano do caso
- Ambiente e condições iniciais: [versões, dados exclusivamente sintéticos, isolamento; métrica e condições para RNF].
- Procedimento: [passos ou comando reproduzível e seguro; referência ao arquivo de teste].
- Esperado: [comportamento e estado observável segundo AC, sem adaptar ao código].
- Cobertura/limite: [o que verifica e o que não verifica; outros TEST necessários].

## Execuções
Reutilizar o ID do caso em diferentes execuções; cada RUN é distinto. Não preencher resultado observado antes de executar. Estados: PASSOU / FALHOU / NAO_EXECUTADO / NAO_APLICAVEL (justificativa e revisão).

| Execução | SHA testado | Ambiente, dados e procedimento efetivo | Executor humano / data | Esperado / observado real | Estado | Evidência / limite / BUG |
|---|---|---|---|---|---|---|
| RUN-[nnn] | [SHA ou não testado] | [condições/comando] | [papel/data] | [esperado; observado ou não executado] | NAO_EXECUTADO | [link sanitizado ou pendente] |

## Inspeção da evidência
- [ ] Caso rastreado a AC e revisão, capaz de verificar comportamento e estado.
- [ ] Estado real, esperado/observado, procedimento, SHA e limites identificáveis; NAO_APLICAVEL justificado e revisado.
- [ ] Falha ou caso obrigatório ausente registrado, com impacto e retorno; não liberar integração se gate falhar.
- Revisor humano: [parecer, execução examinada, data e link].
