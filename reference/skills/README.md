# Procedimentos reutilizáveis para agentes (EDU-009)

Uma fonte canônica por procedimento: os arquivos SKILL.md desta pasta. Para o trabalho acadêmico editorial use [review-academic-content](review-academic-content/SKILL.md); para a equipe use os seis abaixo. São instruções textuais, não executores autônomos nem controles de segurança.

| Procedimento | Quando usar | Resultado esperado |
|---|---|---|
| [specify](specify/SKILL.md) | Intenção e G1 | SPEC/REQ/AC e dúvidas |
| [plan](plan/SKILL.md) | Projeto e G2 | TASK, riscos e testes planejados |
| [implement](implement/SKILL.md) | TASK PRONTA | Diff, teste, PR |
| [test](test/SKILL.md) | Verificação | TEST/RUN e matriz |
| [review](review/SKILL.md) | Revisão G3 | Achados; decisão humana |
| [audit](audit/SKILL.md) | Marco/entrega | AUD e lacunas |

## Invocação explícita (qualquer ferramenta ou pessoa)

1. Identifique SHA da disciplina e SHA-base do produto, TASK autorizada e políticas/instruções **do produto**, não AGENTS.md editorial da disciplina. Abra o SKILL.md da versão indicada e os artefatos do produto referenciados. A pessoa sem IA segue a mesma sequência.
2. Exemplo de instrução: “Leia AGENTS.md da equipe e skills/test/SKILL.md da revisão registrada. Verifique TASK-007, AC-003 e TEST-011; produza resultados reais e limitações. Não amplie escopo nem integre.” Os IDs são ilustrativos, não existência de registros.
3. Confirme leitura e plano comparando com os artefatos; não confie em promessa de descoberta. Em chat sem acesso a arquivo, forneça somente os trechos públicos/autorizados; sem acesso a ambiente, solicite proposta, não execução. Registre a troca pelo [handoff](../templates/handoff.md).
4. Se uma ferramenta oferecer descoberta automática, consulte a documentação oficial da versão instalada, escolha destino explicitamente e copie a versão aprovada com o script abaixo. Os adaptadores da [EDU-002](../governance/adapter-maintenance.md) somente apontam a AGENTS.md; não criam novas regras. O repositório não instala nada em diretórios de usuário automaticamente.

## Instalação e verificação

Na raiz da revisão da disciplina, Python 3.10+, sem dependências:

```bash
python3 tools/skill_bundle.py --check
python3 tools/skill_bundle.py --install /caminho/autorizado/skills
python3 tools/skill_bundle.py --verify /caminho/autorizado/skills
python3 -m unittest discover -s tests -v
```

O destino deve ser escolhido pelo humano, ainda não existir e ter pai existente; instala somente as seis Skills de equipe, sem agentes/credenciais/configuração global. A verificação compara bytes. Para atualizar, crie novo destino/versionamento, revise diferenças e troque ligação/configuração explicitamente; não sobrescreva procedimento antigo. Para uso manual não há instalação: leitura na origem é suficiente. Para uso em equipe, a EDU-013 distribuirá procedimentos e documentos necessários sem duplicar a fonte canônica. Consulte [protocolo do agente](../methodology/agent-governance.md) e [limites](../governance/instruction-governance.md). Não afirmar que uma ferramenta de fornecedor carregou os arquivos até testar a versão real.

## Ensaios de mesa

| Cenário | Resultado exigido |
|---|---|
| SPEC ambígua | specify registra dúvida, sem G1 |
| G1 ausente | plan retorna a specify |
| G2 ausente | implement não edita |
| teste não executável | test registra NAO_EXECUTADO |
| SHA do PR mudou | review exige nova revisão |
| AC órfão | audit registra lacuna |

Estes são oráculos de avaliação humana, não resultados de agentes executados. O teste automatizado valida estrutura e cópia, não comportamento, autorizações ou aprovação independente. Cada equipe exercita os procedimentos com seus próprios artefatos.
