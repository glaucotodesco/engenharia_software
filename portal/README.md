# Portal acadêmico — EDU-014

A fonte única permanece Markdown em main. O portal é derivado; não editar HTML gerado para mudar conteúdo acadêmico.

## Decisão técnica

Avaliamos [MkDocs](https://www.mkdocs.org/user-guide/configuration/) (navegação, tema, configuração, validação estrita) e [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) (hospedagem por branch ou Actions). MkDocs exigiria instalar dependências ou copiar documentos para um docs_dir; Pandoc permite processar diretamente a estrutura aprovada e já está disponível no ambiente de validação. Escolha nesta versão: Pandoc GFM + Python padrão, saída HTML sem JS externo; Pages como publicação estática, somente após autorização. Sem dependência de agente/modelo.

## Build e conferência

Python 3.10+ e Pandoc 3.x (teste local 3.1.11.1). Na raiz de clone aprovado:

```bash
python3 tools/build_portal.py --dest ../portal-build --revision "$(git rev-parse HEAD)"
python3 tools/check_portal.py ../portal-build
```

Use SHA completo da versão realmente lida, working tree limpo e destino novo. A origem é lista explícita de pastas acadêmicas Markdown; não publica branches de alunos, logs, anexos, ferramentas, segredos ou material reservado. Links para arquivos públicos fora da lista apontam ao GitHub na revisão. Links de páginas e âncoras são verificados no build. Mermaid existente aparece como código e possui explicação textual no modelo; não carrega renderizador externo. CSS responsivo, navegação sem mouse, títulos, foco, link de salto, contraste e tabelas com rolagem; revisão estrutural não certifica WCAG.

A CI executa build e verificação em PR/push main, sem permissões de escrita e sem deployment por PR. Para publicar, o professor autoriza Pages e fonte. Depois de publicação, conferir URL e páginas, revisão exibida e links; se indisponível, registrar impedimento e não declarar publicação realizada. O HTML é descartável e reproduzível com mesma versão Pandoc, fontes e SHA.

## Publicação e atualização

Portal público: [Engenharia de Software II](https://glaucotodesco.github.io/engenharia_software/). Em 26/12/2026 o professor autorizou a habilitação/publicação, a branch derivada `gh-pages` foi construída do SHA aprovado e a página pública, índice dos encontros e material 07 foram conferidos. Evidências e origem em [Issue #13](https://github.com/glaucotodesco/engenharia_software/issues/13). A tela administrativa de Pages não foi acessível na sessão; a validação pública não prova configurações administrativas específicas.

Para atualizar: depois de integração autorizada e CI verde, gerar a partir da main limpa no SHA exato, validar links e revisar a lista integral de saída; substituir exclusivamente a árvore derivada em `gh-pages` por commit fast-forward, sem editar main ou reaproveitar HTML antigo. Conferir hash dos arquivos remotos e a URL pública com SHA atualizado antes de anunciar a nova versão. Uma falha de publicação deve ser registrada, sem apagar a versão anterior nem mudar configurações sem autorização. A CI documental é de leitura: não publica automaticamente a cada PR/push.
