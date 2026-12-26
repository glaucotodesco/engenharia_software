# Template versionado para equipes — EDU-013

O template é um **gerador a partir da revisão aprovada da própria disciplina**, não um segundo repositório canônico. O diretório [team-starter](../team-starter/README.md) contém somente boilerplate de organização e verificação. Os Markdown de referência e Skills são exportados sem reescrita para reference/, identificados por SHA do commit e hashes de conteúdo no SOURCE.json. A raiz contém AGENTS.md do produto; a referência editorial é consultada como fonte, não autoridade de tarefa do produto. Linguagem, framework, dados e código continuam decisões de cada equipe.

## Inicialização reproduzível

Pré-requisitos: Git e Python 3.10+, clone da disciplina e SHA completo **integrado e aprovado** contendo EDU-013. A pessoa confere esse SHA no GitHub; o gerador verifica identidade do commit, não aprovação. Na raiz do clone:

```bash
python3 tools/init_team.py --revision SHA_COMPLETO_APROVADO --dest ../equipe-piloto
cd ../equipe-piloto
python3 tools/check_team.py
git init -b main
git add .
git commit -m "chore: bootstrap autorizado e referência acadêmica"
```

O destino deve ser novo e ter pai existente. Não instala IA, não cria conta/repo remoto, não altera permissões, não expõe chaves. O professor autoriza repo de equipe, visibilidade e acesso individual; equipe registra bootstrap; após inicialização toda mudança à main passa por PR. No GitHub, crie repo vazio autorizado, configure o remote da equipe, envie commit inicial somente para bootstrap e registre referência. Não usar repo da disciplina como remote de trabalho. A política de retenção/visibilidade das equipes depende da oferta.

## Rotina mínima

- Leia AGENTS.md, SOURCE.json e reference/skills/README.md; os seis procedimentos são os mesmos bytes aprovados. Os caminhos de referência são relativos a reference/ e caminhos do produto à raiz. Em agentes sem descoberta, leitura explícita.
- Estruture docs/, src/, tests/ conforme arquitetura autorizada. O check estrutural detecta ausência e deriva da referência; registre comando, SHA e resultado. Acrescente build/teste do produto a partir da escolha de stack; no encontro 11 configure pipeline com permissões mínimas e ambiente autorizado.
- Crie Issue, branch e PR com modelo incluído; use G1/G2/G3 e DoD. Se proteção e checks obrigatórios estiverem disponíveis e autorizados, configure exigência de PR, revisão e validações; confirme por teste seguro, documente limitações da plataforma. Se não, mantenha integrador humano autorizado e revisor distinto, conferência do SHA e pós-merge. Não alegar proteção ativa sem verificação.
- Atualizar referência via nova geração em diretório separado e comparar SOURCE.json/arquivos em PR autorizado. Não sobrescrever docs/código do produto. Registrar nova revisão, diferenças e validação.

## Piloto

O piloto é um produto de demonstração fictício (catálogo de materiais), não reservas de salas. O teste de bootstrap, validação, deriva e fluxo Git/revisão/merge foi registrado no [PR EDU-013](https://github.com/glaucotodesco/engenharia_software/pull/27); não inventar aprovação independente humana ou afirmar configuração de proteção institucional. O template é publicado na main da disciplina após integração autorizada, não marcado automaticamente como repositório GitHub Template nem criado em outra organização.
