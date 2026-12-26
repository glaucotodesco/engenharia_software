# Repositório inicial da equipe

Template didático, independente de linguagem e agente, não é implementação do projeto avaliado. Leia [referência acadêmica](reference/README.md) (snapshot e revisão em SOURCE.json) e [instruções da equipe](AGENTS.md). O professor indica domínio, oferta e ambiente autorizados.

## Primeira atividade

1. Atribua papéis e responsável humano, registre acordo e revisão de disciplina na primeira Issue; preencha visão/SPEC com modelos de [artefatos](reference/templates/README.md).
2. Mantenha docs do produto em docs/, código em src/, testes em tests/ conforme stack decidida e justificada. Os README iniciais não são solução. Não copiar dados pessoais nem segredos.
3. Execute `python3 tools/check_team.py` e registre resultado real; depois que a equipe escolher stack, acrescente verificações de build/teste pertinentes. O check do template não é teste funcional.
4. Inicialize main (única exceção de bootstrap), registre commit inicial e configure repo GitHub autorizado. A seguir, especificar, planejar, executar em branch, abrir PR com revisão humana independente, conferir a revisão exata e main após merge. Veja [processo](reference/methodology/development-lifecycle.md).
5. Use GitHub rulesets/proteção de branch e checks requeridos quando o plano/autorizações permitirem; nunca modificar proteção para contornar falha. Se indisponíveis, documentar controle manual de integrador autorizado e revisão independente, conferência de SHA e pós-merge. Não declarar enforcement automático.

Para atualização, registre novo snapshot em tarefa/PR, compare alterações de referência, confirme gates/políticas atuais e preserve as especificações do produto. Não editar referência para mascarar divergência; a fonte continua o repo da disciplina.
