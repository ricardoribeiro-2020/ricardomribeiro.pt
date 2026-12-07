# ricardomribeiro.pt

Página pessoal de Ricardo Mendes Ribeiro.

Páginas publicadas (ficheiros únicos, com estilos e imagens incluídos):

- `index.html` e `en/index.html` — página inicial, em português e em inglês.
- `investigacao/index.html` e `en/research/index.html` — publicações, projectos e afiliações.

Para alterar, edita-se em `src/` e corre-se `python3 src/build.py`:

- `src/template.html` e `src/template.en.html` — texto da página inicial.
- `src/research_data.py` — publicações, projectos e afiliações (uma só lista para as duas línguas).
- `src/style.css` — estilo comum a todas as páginas.

## Árvore genealógica (`familia/`)

`familia/` é o relatório "Narrated Web Site" exportado do Gramps, publicado em
`/familia/`. Para actualizar: exportar de novo no Gramps e correr

    python3 src/familia.py <pasta exportada>

O script copia a pasta para `familia/`, acrescenta "Introduction" ao menu de
todas as páginas e cria `familia/introduction.html` (o texto da introdução
está no próprio script).
