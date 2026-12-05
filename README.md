# Guias de tecnologia

Repositório de guias práticos para pessoas que trabalham com tecnologia.

## Organização

Os guias ficam em `guias/`, agrupados por tecnologia. Use um arquivo Markdown
por assunto:

```text
guias/
└── <tecnologia>/
    └── <assunto>.md
```

Por exemplo, guias sobre Git ficam em `guias/git/`. Cada guia deve ter um título
claro e, quando fizer sentido, seções para pré-requisitos, passos, validação,
solução de problemas e referências.

## Guias

- [Autenticação do Git CLI](guias/git/autenticacao-git-cli.md)
- [GitHub Achievements](guias/github/achievements.md)

## Validação

O CI valida a formatação Markdown, a hierarquia dos títulos e os links internos
em pull requests. A verificação de links roda offline, sem depender da
disponibilidade de serviços externos.

Para verificar localmente a hierarquia dos títulos em todos os guias:

```bash
python3 scripts/check_markdown_headings.py
```
