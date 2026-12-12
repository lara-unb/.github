"""Monta o site do LARA (lara-unb.github.io) a partir deste repositório.

Copia as páginas escritas para o site (``site/paginas``) e os documentos da raiz (política, checklist, guia de
contribuição, conduta, manutenção e prompts) para ``site/docs``, troca os links entre eles por links do site,
gera a página de validades a partir do ``validades.yml`` e preenche os números da página inicial pela API do
GitHub. Depois disso, ``mkdocs build`` dentro de ``site/`` gera o HTML.

Uso::

    python ferramentas/montar_site.py lara-unb
"""

import json
import os
import re
import shutil
import unicodedata
import sys
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PAGINAS = RAIZ / "site" / "paginas"
DOCS = RAIZ / "site" / "docs"

COPIAS = {
    "POLITICA.md": "regras/politica.md",
    "CHECKLIST.md": "regras/checklist.md",
    "CONTRIBUTING.md": "regras/contribuir.md",
    "CODE_OF_CONDUCT.md": "regras/conduta.md",
    "MANUTENCAO.md": "manutencao/manutencao.md",
    "prompts/README.md": "prompts/readme.md",
    "prompts/comentarios.md": "prompts/comentarios.md",
}


def api(caminho):
    """Consulta a API do GitHub, com token se houver um em GITHUB_TOKEN.

    Args:
        caminho: Parte da URL depois de ``https://api.github.com/``.

    Returns:
        A resposta convertida de JSON, ou ``None`` se a consulta falhar.
    """
    token = os.environ.get("GITHUB_TOKEN", "")
    req = urllib.request.Request(f"https://api.github.com/{caminho}",
                                 headers={"Accept": "application/vnd.github+json",
                                          **({"Authorization": f"Bearer {token}"} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


def paginado(caminho):
    """Junta todas as páginas de uma lista da API do GitHub.

    Args:
        caminho: Caminho da lista, sem os parâmetros de página.

    Returns:
        Lista com os itens de todas as páginas (vazia se a consulta falhar).
    """
    itens, pagina = [], 1
    while True:
        lote = api(f"{caminho}?per_page=100&page={pagina}")
        if not lote:
            return itens
        itens += lote
        if len(lote) < 100:
            return itens
        pagina += 1


def numeros(org):
    """Calcula os números da página inicial.

    Args:
        org: Nome da organização no GitHub.

    Returns:
        Dicionário com os valores que substituem os marcadores ``{{...}}`` da página inicial.
    """
    repos = [r for r in paginado(f"orgs/{org}/repos")
             if not r.get("private") and not r.get("fork") and r["name"] != ".github"]
    agora = datetime.now(timezone.utc)
    ativos = sum(1 for r in repos if r.get("pushed_at") and not r.get("archived") and
                 (agora - datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days <= 365)
    membros = len(paginado(f"orgs/{org}/public_members")) if not os.environ.get("GITHUB_TOKEN") else \
        len(paginado(f"orgs/{org}/members"))
    return {"REPOS": str(len(repos) or "—"), "ATIVOS": str(ativos if repos else "—"),
            "MEMBROS": str(membros or "—"), "DATA": date.today().strftime("%d/%m/%Y")}


def ancora(texto):
    """Converte uma âncora com acentos no formato que o MkDocs gera para os títulos.

    Args:
        texto: Âncora como foi escrita no link, com ou sem o ``#``.

    Returns:
        A âncora sem acentos, em minúsculas e com hífen.
    """
    sem = unicodedata.normalize("NFKD", texto.lstrip("#")).encode("ascii", "ignore").decode()
    return "#" + re.sub(r"[^a-z0-9-]", "", sem.lower().replace(" ", "-"))


def trocar_links(texto, destino):
    """Troca links entre documentos do repositório por links entre páginas do site.

    Args:
        texto: Conteúdo Markdown copiado da raiz.
        destino: Caminho da página no site, relativo a ``docs``.

    Returns:
        O texto com os links ajustados.
    """
    nivel = "../" * destino.count("/")
    mapa = {orig: dest for orig, dest in COPIAS.items()}
    for orig, dest in mapa.items():
        nome = orig.split("/")[-1]
        for forma in (f"https://github.com/lara-unb/.github/blob/main/{orig}", orig, nome if "/" not in orig else orig):
            texto = re.sub(r"\]\(" + re.escape(forma) + r"(#[^)]*)?\)", lambda m: f"]({nivel}{dest}{ancora(m.group(1)) if m.group(1) else ''})",
                           texto)
    texto = re.sub(r"\]\((?!https?://|#|\.\./|mailto:)([^)]+)\)",
                   lambda m: f"](https://github.com/lara-unb/.github/blob/main/{m.group(1)})"
                   if not m.group(1).endswith(".md") or m.group(1) not in mapa else m.group(0), texto)
    return texto


def validades():
    """Gera a página de validades a partir do ``validades.yml``.

    Returns:
        Conteúdo Markdown da página.
    """
    itens, atual = [], None
    for linha in (RAIZ / "validades.yml").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- nome:\s*(.+)$", linha)
        if m:
            atual = {"nome": m.group(1).strip().strip('"')}
            itens.append(atual)
            continue
        m = re.match(r"^  (\w+):\s*(.*)$", linha)
        if m and atual is not None:
            atual[m.group(1)] = m.group(2).strip().strip('"')
    hoje = date.today()

    def situacao(item):
        """Diz a situação de um item pela data de fim e pela data de ciência.

        Args:
            item: Dicionário com os campos do item.

        Returns:
            Texto curto com a situação.
        """
        vence = item.get("vence")
        if not vence:
            return "sem data de fim; revisar em " + item.get("revisar", "—")
        dias = (date.fromisoformat(vence) - hoje).days
        if dias < 0 and item.get("ciente_ate"):
            return f"vencido, permitido até {item['ciente_ate']}"
        if dias < 0:
            return "**vencido**"
        if dias <= 120:
            return f"**vence em {dias} dias**"
        return "em dia"

    linhas = ["# Validades", "",
              "Tudo o que o sistema de repositórios do LARA usa e que pode vencer, sair do ar ou mudar de regra. Um "
              "robô confere esta lista todo mês e abre uma *issue* quando algo pede ação. Fonte: "
              "[validades.yml](https://github.com/lara-unb/.github/blob/main/validades.yml).", "",
              f"Situação em {hoje.strftime('%d/%m/%Y')}.", "",
              "| Item | Tipo | Vence | Situação | Se parar |", "|---|---|---|---|---|"]
    for i in itens:
        linhas.append(f"| {i['nome']} | {i.get('tipo', '')} | {i.get('vence', '') or '—'} | {situacao(i)} | "
                      f"{i.get('se_parar', '').replace('|', '/')} |")
    return "\n".join(linhas) + "\n"


def main():
    """Monta a pasta ``site/docs`` completa."""
    org = sys.argv[1] if len(sys.argv) > 1 else "lara-unb"
    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(PAGINAS, DOCS)
    for orig, dest in COPIAS.items():
        alvo = DOCS / dest
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(trocar_links((RAIZ / orig).read_text(encoding="utf-8"), dest), encoding="utf-8")
    (DOCS / "manutencao" / "validades.md").write_text(validades(), encoding="utf-8")
    pasta_adr = DOCS / "decisoes"
    pasta_adr.mkdir(exist_ok=True)
    for adr in sorted((RAIZ / "adr").glob("*.md")):
        nome = "index.md" if adr.name == "README.md" else adr.name
        (pasta_adr / nome).write_text(adr.read_text(encoding="utf-8"), encoding="utf-8")
    inicio = DOCS / "index.md"
    texto = inicio.read_text(encoding="utf-8")
    for chave, valor in numeros(org).items():
        texto = texto.replace("{{" + chave + "}}", valor)
    inicio.write_text(texto, encoding="utf-8")
    print(f"site/docs montado para {org}")


if __name__ == "__main__":
    main()
