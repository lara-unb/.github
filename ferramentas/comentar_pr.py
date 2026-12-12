"""Escreve no pull request, em português, o que falta para juntar e onde clicar para corrigir.

Junta o resultado do checklist (``checklist.json``) e da qualidade do código (``codigo.json``) num único
comentário, com um link que já abre o arquivo para edição na branch do pull request. O comentário é
atualizado a cada envio, em vez de se repetir.

Sem permissão para comentar (por exemplo, em repositórios com a versão antiga do workflow, ou em pull
requests abertos pelo Dependabot), só avisa no log e sai sem erro.

Uso::

    python comentar_pr.py --checklist checklist.json --codigo codigo.json \\
        --repo lara-unb/projeto --pr 3 --branch minha-branch
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

MARCA = "<!-- lara-resumo -->"
API = "https://api.github.com"


def ler_json(caminho):
    """Lê um JSON, devolvendo ``None`` se o arquivo não existir ou estiver quebrado.

    Args:
        caminho: Caminho do arquivo.

    Returns:
        O conteúdo do arquivo ou ``None``.
    """
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (OSError, ValueError):
        return None


def link_edicao(repo, branch, arquivo, linha=None):
    """Monta o link que abre o arquivo no editor do GitHub, já na branch do pull request.

    Args:
        repo: Nome completo do repositório (``dono/nome``).
        branch: Branch do pull request.
        arquivo: Caminho do arquivo dentro do repositório.
        linha: Linha a destacar, se houver.

    Returns:
        O endereço do editor.
    """
    caminho = urllib.parse.quote(f"{branch}/{arquivo}")
    return f"https://github.com/{repo}/edit/{caminho}" + (f"#L{linha}" if linha else "")


def faltas_do_checklist(dados, repo, branch):
    """Transforma os itens obrigatórios que faltam em linhas do comentário.

    Args:
        dados: Conteúdo de ``checklist.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        Lista de linhas em Markdown, uma por item que falta.
    """
    linhas = []
    for item in (dados or {}).get("itens", []):
        if item.get("nivel") != "obrigatório" or item.get("ok") is not False:
            continue
        num = item["num"]
        if num in ("1", "2", "3", "13"):
            onde = f"[abrir o README para editar]({link_edicao(repo, branch, 'README.md')})"
        elif num in ("5a", "5b"):
            onde = (f"[abrir a página do repositório](https://github.com/{repo}) e clicar na engrenagem ao lado "
                    "de *About*")
        else:
            onde = ""
        detalhe = f" ({item['detalhe']})" if item.get("detalhe") else ""
        dica = item["dica"].replace("no site do LARA, em Pedir à IA",
                                    "em [Pedir à IA](https://lara-unb.github.io/prompts/readme/)")
        linhas.append(f"**{item['titulo']}**{detalhe}. {dica}" + (f" → {onde}." if onde else ""))
    return linhas


def faltas_do_codigo(dados, repo, branch):
    """Transforma o que bloqueia no código em linhas do comentário, com link para a linha certa.

    Args:
        dados: Conteúdo de ``codigo.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        Lista de linhas em Markdown, uma por arquivo (no máximo 10), com os problemas daquele arquivo
        e um único link que abre o arquivo na primeira linha com problema.
    """
    dados = dados or {}
    problemas = ((dados.get("python") or {}).get("erros_que_impedem_rodar", [])
                 + (dados.get("codigo_novo") or {}).get("sem_explicacao", [])
                 + (dados.get("codigo_novo") or {}).get("erros_cppcheck", []))
    por_arquivo, soltos = {}, []
    for problema in problemas:
        m = re.match(r"(.+?):(\d+):\s*(.*)", problema)
        if m:
            por_arquivo.setdefault(m.group(1), []).append((int(m.group(2)), m.group(3)))
        else:
            soltos.append(problema)
    linhas = []
    for arquivo, itens in list(por_arquivo.items())[:10]:
        itens.sort()
        lista = "; ".join(f"linha {linha}: {texto}" for linha, texto in itens)
        linhas.append(f"**`{arquivo}`**: {lista} → "
                      f"[abrir o arquivo para editar]({link_edicao(repo, branch, arquivo, itens[0][0])}).")
    return linhas + soltos[:max(0, 10 - len(linhas))]


def dica_de_explicacao(dados):
    """Devolve a explicação de como documentar o código, se algum problema for de falta de explicação.

    Args:
        dados: Conteúdo de ``codigo.json``.

    Returns:
        Lista com uma linha em Markdown, ou vazia.
    """
    faltas = ((dados or {}).get("codigo_novo") or {}).get("sem_explicacao", [])
    if not faltas:
        return []
    return ["Como explicar: em Python, uma frase entre `\"\"\"` logo abaixo do `def` ou no topo do arquivo; "
            "em C/C++, um bloco `/** ... */` logo acima da função. Para pedir a uma IA, veja o que dizer em "
            "[Pedir à IA](https://lara-unb.github.io/prompts/comentarios/)."]


def montar(checklist, codigo, repo, branch):
    """Monta o texto do comentário.

    Args:
        checklist: Conteúdo de ``checklist.json`` ou ``None``.
        codigo: Conteúdo de ``codigo.json`` ou ``None``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        O comentário em Markdown.
    """
    faltas = faltas_do_checklist(checklist, repo, branch) + faltas_do_codigo(codigo, repo, branch)
    rodape = ["", "<sub>Este aviso é da verificação do LARA e se atualiza a cada envio. Regras e exemplos: "
              "[lara-unb.github.io](https://lara-unb.github.io).</sub>"]
    if checklist is None and codigo is None:
        return "\n".join([MARCA, "### Verificação do LARA", "",
                          "Não consegui ler o resultado desta vez. Clique em **Details** ao lado da verificação "
                          "para ver o motivo."] + rodape)
    if not faltas:
        return "\n".join([MARCA, "### Verificação do LARA: tudo certo", "",
                          "Pode juntar: clique em **Merge pull request** e depois em **Confirm merge**."] + rodape)
    cabeca = [MARCA, f"### Verificação do LARA: falta{'m' if len(faltas) > 1 else ''} {len(faltas)} "
              f"coisa{'s' if len(faltas) > 1 else ''} para juntar", "",
              f"Corrija pelos links abaixo: eles já abrem o arquivo na branch `{branch}`. Ao clicar em "
              "**Commit changes**, deixe marcado *Commit directly to the "
              f"`{branch}` branch*. A verificação roda de novo sozinha em um ou dois minutos.", ""]
    corpo = [f"{n}. {linha}" for n, linha in enumerate(faltas, 1)]
    dica = dica_de_explicacao(codigo)
    return "\n".join(cabeca + corpo + ([""] + dica if dica else []) + rodape)


def chamar(metodo, caminho, token, corpo=None):
    """Chama a API REST do GitHub.

    Args:
        metodo: GET, POST ou PATCH.
        caminho: Caminho depois de ``https://api.github.com``.
        token: Token do GitHub Actions.
        corpo: Dicionário enviado como JSON, ou ``None``.

    Returns:
        Par ``(código HTTP, resposta)``.
    """
    dados = json.dumps(corpo).encode("utf-8") if corpo is not None else None
    pedido = urllib.request.Request(API + caminho, data=dados, method=metodo, headers={
        "Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}",
        "User-Agent": "lara-comentario/1.0", "X-GitHub-Api-Version": "2022-11-28"})
    try:
        with urllib.request.urlopen(pedido, timeout=30) as resposta:
            texto = resposta.read().decode("utf-8")
            return resposta.status, json.loads(texto) if texto else None
    except urllib.error.HTTPError as erro:
        return erro.code, erro.read().decode("utf-8", errors="replace")


def publicar(texto, repo, pr, token):
    """Cria o comentário no pull request ou atualiza o que já existe.

    Args:
        texto: Comentário em Markdown.
        repo: Nome completo do repositório.
        pr: Número do pull request.
        token: Token do GitHub Actions.

    Returns:
        ``True`` se publicou.
    """
    codigo, comentarios = chamar("GET", f"/repos/{repo}/issues/{pr}/comments?per_page=100", token)
    existente = next((c for c in comentarios if MARCA in (c.get("body") or "")), None) \
        if codigo == 200 and isinstance(comentarios, list) else None
    if existente:
        codigo, resposta = chamar("PATCH", f"/repos/{repo}/issues/comments/{existente['id']}", token, {"body": texto})
    else:
        codigo, resposta = chamar("POST", f"/repos/{repo}/issues/{pr}/comments", token, {"body": texto})
    if codigo not in (200, 201):
        print(f"::warning title=LARA::Não foi possível comentar no pull request ({codigo}). Para ligar o aviso, "
              "dê ao workflow a permissão 'pull-requests: write' (veja o qualidade.yml do modelo do LARA).")
        return False
    return True


def main():
    """Lê os argumentos, monta o comentário e publica."""
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description="Comenta no pull request o que falta para juntar.")
    p.add_argument("--checklist", default="checklist.json")
    p.add_argument("--codigo", default="codigo.json")
    p.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", ""))
    p.add_argument("--pr", required=True)
    p.add_argument("--branch", required=True)
    p.add_argument("--so-mostrar", action="store_true", help="mostra o comentário sem publicar")
    a = p.parse_args()
    texto = montar(ler_json(a.checklist), ler_json(a.codigo), a.repo, a.branch)
    print(texto)
    if not a.so_mostrar:
        publicar(texto, a.repo, a.pr, os.environ.get("GITHUB_TOKEN", ""))


if __name__ == "__main__":
    main()
