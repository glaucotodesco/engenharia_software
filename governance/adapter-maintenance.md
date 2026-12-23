# Manutenção dos adaptadores de agentes (EDU-002)

O documento [AGENTS.md](../AGENTS.md) é a entrada canônica, e os demais arquivos têm apenas a função de orientar sua leitura. Nenhuma regra editorial, acadêmica ou de autonomia é copiada para adaptadores. Políticas de domínio são mantidas no caminho indicado pela [arquitetura de conteúdo](content-architecture.md).

## Inventário

| Agente | Arquivo do repositório | Uso pretendido |
|---|---|---|
| Codex | [AGENTS.md](../AGENTS.md) | Entrada canônica |
| Claude Code | [CLAUDE.md](../CLAUDE.md) | Adaptador de encaminhamento |
| Gemini CLI | [GEMINI.md](../GEMINI.md) | Adaptador de encaminhamento |
| GitHub Copilot | [copilot-instructions.md](../.github/copilot-instructions.md) | Adaptador de encaminhamento |
| Cursor | [course-governance.mdc](../.cursor/rules/course-governance.mdc) | Adaptador de encaminhamento com metadados de regra |
| Outros / uso manual | AGENTS.md | Leitura explícita no contexto da tarefa |

Os caminhos de integração são convenções adotadas no repositório. Descoberta automática, interpretação, disponibilidade de Skills e consumo de referências variam por versão e ambiente; não se afirma que cada fornecedor carregue os arquivos automaticamente. O agente deve abrir AGENTS.md e referências explicitamente se precisar, antes de editar. Em caso de incompatibilidade, registrar a limitação e utilizar o procedimento de leitura manual; se nem isso for possível, não executar a tarefa autonomamente.

## Atualizar instruções

1. Abrir Issue que descreva a mudança, motivação e impacto. Ler a fonte canônica e políticas; não alterar adaptadores para contornar restrições.
2. Modificar AGENTS.md ou o documento canônico de domínio em branch própria. Se incluir nova integração, propor mudança do inventário e do gerador; não criar regras paralelas.
3. Na raiz do repositório, com Python 3.10+ e sem dependências externas, executar:

```bash
python3 tools/agent_adapters.py --write
python3 tools/agent_adapters.py --check
python3 -m unittest discover -s tests -p 'test_agent_adapters.py' -v
```

`--write` é intencional e regrava exclusivamente os quatro caminhos de adaptador previstos pelo gerador; não modifica AGENTS.md. `--check` é somente leitura e retorna código de saída diferente de zero se a entrada canônica estiver ausente/vazia, ou se algum adaptador estiver ausente, ilegível ou divergir do conteúdo esperado. Uma mudança apenas na política canônica não precisa alterar o texto do adaptador: é o ponteiro que deve permanecer canônico. Os quatro caminhos usam UTF-8 e LF, com atributos Git específicos em [.gitattributes](../.gitattributes), para reduzir divergências de checkout entre sistemas.
4. Revisar o diff e registrar comandos, resultados e limitações no PR; checar links e privacidade. Em caso de alteração de convenção por fornecedor, conferir documentação oficial aplicável, incorporar a referência e atualizar gerador, testes e adaptador conjuntamente.
5. Obter aprovação docente da versão exata e integrar conforme [CONTRIBUTING.md](../CONTRIBUTING.md).

## O que a verificação prova (e o que não prova)

O [gerador/validador](../tools/agent_adapters.py) garante igualdade textual exata, inventário explícito e referência uniforme a AGENTS.md. Os [testes](../tests/test_agent_adapters.py) exercitam caso positivo, divergência, ausência, proteção da fonte e sincronização. É uma verificação local, não um controle obrigatório do GitHub. Não prova descoberta automática por fornecedor, execução de Skills nem obediência a instruções; esses comportamentos exigem experimentos no ambiente real, registrados sem material reservado. Automação de CI e integrações de agentes ficam para etapas posteriores.
