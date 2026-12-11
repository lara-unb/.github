"""Gera a página inicial da organização (``profile/README.md``).

Lê o modelo ``modelos/perfil.md`` e troca ``{{ORG}}`` pelo nome da organização e
``{{REPOSITORIOS}}`` pela tabela de repositórios públicos, com o selo de qualidade
de quem já ligou a verificação. Roda toda segunda-feira pelo ``perfil.yml``.

Uso::

    python gerar_perfil.py lara-unb
"""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TIPOS = {"projeto-": "projeto", "pacote-": "pacote", "tutorial-": "tutorial", "trabalho-": "trabalho",
         "artigo-": "artigo"}
ATIVO_DIAS = 365


def api(caminho, token):
    """Faz uma consulta GET na API do GitHub.

    Args:
        caminho: Parte da URL depois de ``https://api.github.com/``.
        token: Token de acesso; vazio faz a consulta sem autenticação.

    Returns:
        A resposta já convertida de JSON, ou ``None`` se a consulta falhar.
    """
    req = urllib.request.Request(f"https://api.github.com/{caminho}",
                                 headers={"Accept": "application/vnd.github+json",
                                          **({"Authorization": f"Bearer {token}"} if token else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except (OSError, ValueError):
        return None


def repositorios(org, token):
    """Lista todos os repositórios públicos da organização, página por página.

    Args:
        org: Nome da organização no GitHub.
        token: Token de acesso à API.

    Returns:
        Lista com os dados de cada repositório, como a API devolve.
    """
    todos, pagina = [], 1
    while True:
        lote = api(f"orgs/{org}/repos?type=public&per_page=100&page={pagina}", token) or []
        todos += lote
        if len(lote) < 100:
            return todos
        pagina += 1


def ler_areas(raiz):
    """Lê o ``areas.yml``: o nome de cada área, o topic que a indica e os repositórios dela.

    Args:
        raiz: Pasta do repositório ``.github``.

    Returns:
        Lista de tuplas ``(área, topic, conjunto de repositórios)``, na ordem do arquivo.
    """
    caminho = raiz / "areas.yml"
    if not caminho.exists():
        return []
    areas, atual, juntando = [], None, False
    for bruta in caminho.read_text(encoding="utf-8").splitlines():
        linha_ = bruta.split("#", 1)[0].rstrip()
        if not linha_.strip():
            continue
        if not linha_.startswith(" ") and linha_.endswith(":"):
            atual = [linha_[:-1].strip(), "", set()]
            areas.append(atual)
            juntando = False
        elif atual is not None and linha_.strip().startswith("topic:"):
            atual[1] = linha_.split(":", 1)[1].strip()
        elif atual is not None and (linha_.strip().startswith("repositorios:") or juntando):
            trecho = linha_.split(":", 1)[1] if linha_.strip().startswith("repositorios:") else linha_
            atual[2].update(n.strip() for n in trecho.replace("[", "").replace("]", "").split(",") if n.strip())
            juntando = "]" not in trecho
    return [tuple(a) for a in areas]


def area_de(r, areas):
    """Diz a área de um repositório, primeiro pelo topic e depois pela lista do ``areas.yml``.

    Args:
        r: Dados do repositório devolvidos pela API.
        areas: Áreas lidas por ``ler_areas``.

    Returns:
        Nome da área, ou ``Outros``.
    """
    topics = set(r.get("topics") or [])
    for nome, topic, _ in areas:
        if topic and topic in topics:
            return nome
    for nome, _, lista in areas:
        if r["name"] in lista:
            return nome
    return "Outros"


def tipo(nome):
    """Diz o tipo do repositório pelo prefixo do nome (``projeto-``, ``pacote-``...).

    Args:
        nome: Nome do repositório.

    Returns:
        Rótulo com emoji, ou ``—`` se o nome não seguir a convenção.
    """
    for prefixo, rotulo in TIPOS.items():
        if nome.startswith(prefixo):
            return rotulo
    return "—"


def linha(org, r, token, area=None):
    """Monta a linha da tabela de um repositório.

    Args:
        org: Nome da organização.
        r: Dados do repositório devolvidos pela API.
        token: Token de acesso à API.
        area: Nome da área, para a tabela dos ativos; ``None`` omite a coluna.

    Returns:
        Linha em Markdown com nome, descrição, área (se pedida), selo de qualidade e data.
    """
    nome = r["name"]
    tem_ci = api(f"repos/{org}/{nome}/contents/.github/workflows/qualidade.yml", token) is not None
    selo = (f"[![Qualidade](https://github.com/{org}/{nome}/actions/workflows/qualidade.yml/badge.svg)]"
            f"(https://github.com/{org}/{nome}/actions/workflows/qualidade.yml)") if tem_ci else "—"
    descricao = (r.get("description") or "_sem descrição_").replace("|", "/").strip()
    if len(descricao) > 110:
        descricao = descricao[:107].rsplit(" ", 1)[0] + "…"
    data = r["pushed_at"][:10]
    meio = f" {area} |" if area is not None else ""
    return f"| [{nome}](https://github.com/{org}/{nome}) | {descricao} |{meio} {selo} | {data} |"


def tabela(org, token, areas):
    """Monta a tabela dos repositórios ativos e, abaixo, todos os repositórios agrupados por área.

    Ativo é o repositório não arquivado com mudança nos últimos ``ATIVO_DIAS`` dias.

    Args:
        org: Nome da organização.
        token: Token de acesso à API.
        areas: Áreas lidas por ``ler_areas``.

    Returns:
        Texto em Markdown com o resumo, a tabela dos ativos e uma lista recolhida por área.
    """
    agora = datetime.now(timezone.utc)
    repos = [r for r in repositorios(org, token) if r["name"] != ".github" and not r.get("fork")]
    repos.sort(key=lambda r: r["pushed_at"], reverse=True)
    ativos = [r for r in repos if not r.get("archived") and
              (agora - datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))).days <= ATIVO_DIAS]
    partes = [f"**{len(repos)} repositórios** · {len(ativos)} com mudanças no último ano · atualizado em "
              f"{agora:%d/%m/%Y}", ""]
    if ativos:
        partes += ["### Ativos no último ano", "",
                   "| Repositório | O que é | Área | Qualidade | Última mudança |", "|---|---|---|---|---|"]
        partes += [linha(org, r, token, area_de(r, areas)) for r in ativos]
    partes += ["", "### Todos, por área", ""]
    cab = ["| Repositório | O que é | Qualidade | Última mudança |", "|---|---|---|---|"]
    for nome in [a[0] for a in areas] + ["Outros"]:
        grupo = [r for r in repos if area_de(r, areas) == nome]
        if not grupo:
            continue
        vivos = sum(1 for r in grupo if r in ativos)
        partes += [f"<details><summary><b>{nome}</b> · {len(grupo)} {'repositório' if len(grupo) == 1 else 'repositórios'}, {vivos} {'ativo' if vivos == 1 else 'ativos'}</summary>", ""]
        partes += cab + [linha(org, r, token) for r in grupo] + ["", "</details>", ""]
    return "\n".join(partes)


def main():
    """Lê o modelo, preenche com a organização e a tabela e grava ``profile/README.md``."""
    org = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GITHUB_REPOSITORY_OWNER", "")
    raiz = Path(__file__).resolve().parent.parent
    token = os.environ.get("GITHUB_TOKEN", "")
    modelo = (raiz / "modelos" / "perfil.md").read_text(encoding="utf-8")
    texto = modelo.replace("{{ORG}}", org).replace("{{REPOSITORIOS}}", tabela(org, token, ler_areas(raiz)))
    (raiz / "profile" / "README.md").write_text(texto, encoding="utf-8")
    print(f"profile/README.md gerado para {org}")


if __name__ == "__main__":
    main()
