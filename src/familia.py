#!/usr/bin/env python3
"""Publica a árvore genealógica (relatório "Narrated Web Site" do Gramps) em familia/.

Uso:  python3 src/familia.py [pasta_exportada_pelo_Gramps]

Copia a pasta exportada para familia/, acrescenta "Introduction" ao menu de
todas as páginas e cria familia/introduction.html com o texto abaixo.
Para actualizar a árvore: exportar de novo no Gramps e voltar a correr isto.
"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "arvore1" / "Ricardo_NAVWEB"
DST = ROOT / "familia"

EN = '<span style="color:#727272;">{}</span>'

INTRO = f"""
			<p>
			Esta base de dados está partilhada para ajudar outros pesquisadores a encontrar antepassados.<br />
			{EN.format("This database is being shared to help other researchers to find their ancestry.")}
			</p>
			<p>
			Inclui os meus ascendentes directos e as pessoas que com eles têm antepassados em comum.<br />
			{EN.format("It includes my direct ancestors and the people who share common ancestors with them.")}
			</p>
			<p>
			Nem tudo está como gostaria, mas parte do meu trabalho será 'consertar' algumas metodologias.<br />
			{EN.format("Not everything is as I would wish, but part of my work will be to fix things.")}
			</p>
			<p>
			Foi possível incluir de uma forma abreviada muitos dos registos paroquiais que fui obtendo. Pode haver imprecisões devido sobretudo a não entender a letra ou não reconhecer o lugar.<br />
			{EN.format("It was possible to include an abbreviated version of many parish records. There may be some small errors where I did not understand the handwriting or did not recognise the place.")}
			</p>
			<p>
			Agradeço todas as observações; e fico contentíssimo se conhecer mais primos! O contacto está na <a href="https://www.ricardomribeiro.pt/#contacto">minha página pessoal</a>.<br />
			{EN.format('I do appreciate comments, and I love to find more living relatives! You can contact me through <a href="https://www.ricardomribeiro.pt/en/#contact">my personal page</a>.')}
			</p>
			<p>
			Algumas notas:<br />
			- O site está em parte em inglês e em parte em português; há várias razões para isso, e peço desculpa a todos aqueles a quem este facto incomode.<br />
			{EN.format("- The site is partially in Portuguese and partially in English; there are several reasons for that, and I apologise if this disturbs you.")}
			</p>
			<p>
			- As datas aparecem de várias formas:<br />
			 * completa: em princípio é a data exacta<br />
			 * about: há dados que apontam para essa data<br />
			 * before: há dados que mostram que foi antes dessa data<br />
			 * after: há dados que mostram que foi depois dessa data<br />
			 * estimated about: pura estimativa feita automaticamente pelo software<br />
			{EN.format("- Dates come in several ways:")}<br />
			{EN.format(" * complete: in principle, it's the exact date")}<br />
			{EN.format(" * about: there are reasons to believe it was around this date")}<br />
			{EN.format(" * before: there are reasons to believe it was before this date")}<br />
			{EN.format(" * after: there are reasons to believe it was after this date")}<br />
			{EN.format(" * estimated about: an estimate made automatically by the software")}
			</p>
			<p>
			- Em relação aos locais, fiz a seguinte tradução:<br />
			{EN.format("- This is the translation I made of the Portuguese names of places:")}<br />
			 * Street = lugar, rua, ou outra coisa semelhante<br />
			 * City = Freguesia<br />
			 * County = Concelho<br />
			 * State / Province = Distrito<br />
			 * Country = País
			</p>
			<p>
			<strong>Observações</strong>: Os dados apresentados provêm sobretudo da pesquisa em arquivos paroquiais. Alguns foram obtidos do site Geneall, e outros de tradição oral ou de outros investigadores.<br />
			De qualquer modo, os dados são precisos tanto quanto sei, mas o seu uso para qualquer finalidade é da exclusiva responsabilidade de quem os usa.
			</p>
			<p>
			<strong>{EN.format("Notes")}</strong>{EN.format(": The data presented come mostly from parish archives. Some were obtained from the website Geneall, and some came from oral tradition or from other researchers. Still, the data presented are accurate as far as I know, but their use for any end is the exclusive responsibility of the user.")}
			</p>
"""

MENU = re.compile(r'(<ul class="nav" id="dropmenu">\s*)(<li)')
ITEM = '<li{cls}><a href="{up}introduction.html" title="Introduction">Introduction</a></li>\n\t\t\t\t\t'


def add_menu(html, up, current=False):
    cls = ' class = "CurrentSection"' if current else ""
    out, n = MENU.subn(lambda m: m.group(1) + ITEM.format(cls=cls, up=up) + m.group(2), html, count=1)
    if n != 1:
        raise SystemExit("menu não encontrado")
    return out


def main():
    if not (SRC / "index.html").is_file():
        raise SystemExit(f"não encontro {SRC}/index.html")
    if DST.exists():
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST)

    pages = sorted(DST.rglob("*.html"))
    for page in pages:
        up = "../" * (len(page.relative_to(DST).parts) - 1)
        page.write_text(add_menu(page.read_text(encoding="utf-8"), up), encoding="utf-8")

    # Página de introdução: mesma moldura da página inicial do Gramps.
    base = (SRC / "index.html").read_text(encoding="utf-8")
    start = base.index('<div class="content"')
    end = base.index('<div class="fullclear">')
    head = base[:start].replace(' class = "CurrentSection"', "")
    head = re.sub(r"<title>(.*?) - [^<]*</title>", r"<title>\1 - Introduction</title>", head)
    body = f'<div class="content" id="Introduction">\n\t\t\t<div class="grampsstylednote">{INTRO}\t\t\t</div>\n\t\t</div>\n\t\t'
    intro = add_menu(head, "", current=True) + body + base[end:]
    (DST / "introduction.html").write_text(intro, encoding="utf-8")
    print(f"familia/: {len(pages)} páginas + introduction.html")


if __name__ == "__main__":
    main()
