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


SITE = "https://lara-unb.github.io"
PEDIR_README = f"[Pedir à IA: README]({SITE}/prompts/readme/)"
PEDIR_CODIGO = f"[Pedir à IA: explicar o código]({SITE}/prompts/comentarios/)"
FLAKE8 = {
    "E9": "o Python não consegue ler esta linha (erro de sintaxe ou de recuo)",
    "F63": "comparação escrita de um jeito que sempre dá o mesmo resultado",
    "F7": "comando fora do lugar (por exemplo, `return` fora de função ou `break` fora de laço)",
    "F821": "nome usado sem ter sido criado antes (erro de digitação?)",
    "F822": "nome listado em `__all__` que não existe no arquivo",
    "F823": "variável usada antes de receber valor",
}


def link_envio(repo, branch, pasta=""):
    """Monta o link da página de envio de arquivos do GitHub, já na branch do pull request.

    Args:
        repo: Nome completo do repositório (``dono/nome``).
        branch: Branch do pull request.
        pasta: Pasta de destino dentro do repositório; vazia para a raiz.

    Returns:
        O endereço da página de envio.
    """
    caminho = urllib.parse.quote(f"{branch}/{pasta}".rstrip("/"))
    return f"https://github.com/{repo}/upload/{caminho}"


def link_apagar(repo, branch, arquivo):
    """Monta o link que abre a confirmação para apagar um arquivo na branch do pull request.

    Args:
        repo: Nome completo do repositório.
        branch: Branch do pull request.
        arquivo: Caminho do arquivo.

    Returns:
        O endereço da página de apagar.
    """
    return f"https://github.com/{repo}/delete/{urllib.parse.quote(f'{branch}/{arquivo}')}"


def secoes_do_checklist(dados, repo, branch):
    """Transforma cada item obrigatório que falta numa seção curta do comentário.

    Args:
        dados: Conteúdo de ``checklist.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        Lista de seções; cada seção é ``(título, linhas em Markdown)``.
    """
    secoes = []
    for item in (dados or {}).get("itens", []):
        if item.get("nivel") != "obrigatório" or item.get("ok") is not False:
            continue
        num = item["num"]
        dica = item["dica"].replace("no site do LARA, em Pedir à IA", f"em {PEDIR_README}")
        linhas = [dica]
        if num in ("1", "2", "3", "13"):
            linha = item.get("linha")
            alvo = f"na linha {linha}, a primeira lacuna" if linha else ""
            linhas.append(f"→ [Abrir o README para editar]({link_edicao(repo, branch, 'README.md', linha)})"
                          + (f" ({alvo})" if alvo else "") + ".")
        elif num in ("5a", "5b"):
            linhas.append(f"→ Abra a [página do repositório](https://github.com/{repo}) e clique na engrenagem ao lado "
                          "de *About*.")
        titulo = item["titulo"] + (f": {item['detalhe']}" if item.get("detalhe") else "")
        secoes.append((titulo, linhas))
    return secoes


def separar(problemas):
    """Agrupa mensagens ``arquivo:linha: texto`` por arquivo.

    Args:
        problemas: Mensagens das ferramentas.

    Returns:
        Par ``(por_arquivo, soltos)``: dicionário arquivo → lista de ``(linha, texto)`` ordenada, e as mensagens
        que não seguem o formato.
    """
    por_arquivo, soltos = {}, []
    for problema in problemas:
        m = re.match(r"(.+?):(\d+):\s*(.*)", problema)
        if m:
            por_arquivo.setdefault(m.group(1), []).append((int(m.group(2)), m.group(3)))
        else:
            soltos.append(problema)
    for itens in por_arquivo.values():
        itens.sort()
    return por_arquivo, soltos


def o_que_falta(texto):
    """Resume, em poucas palavras, a falta de explicação apontada pela verificação.

    Args:
        texto: Mensagem como ``função 'ler' sem docstring``.

    Returns:
        O nome entre crases, ou uma frase curta para o caso do topo do arquivo.
    """
    if "topo" in texto:
        return "explicação no topo do arquivo"
    m = re.search(r"'([^']+)'", texto)
    return f"`{m.group(1)}`" if m else texto


def traduzir_erro(texto):
    """Troca a mensagem técnica do flake8 ou do cppcheck por uma frase em português, mantendo a original.

    Args:
        texto: Mensagem depois de ``arquivo:linha:``.

    Returns:
        A frase em português, com a mensagem original entre crases.
    """
    original = re.sub(r"^\d+:\s*", "", texto).strip()
    codigo = re.match(r"([EF]\d+)", original)
    if codigo:
        for prefixo in sorted(FLAKE8, key=len, reverse=True):
            if codigo.group(1).startswith(prefixo):
                return f"{FLAKE8[prefixo]} (`{original}`)"
    return f"erro grave apontado pelo cppcheck (`{original}`)"


def secao_explicacao(dados, repo, branch):
    """Monta a seção das funções e arquivos sem explicação, com uma linha por arquivo.

    Args:
        dados: Conteúdo de ``codigo.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        ``(título, linhas)`` ou ``None`` se não faltar explicação.
    """
    faltas = ((dados or {}).get("codigo_novo") or {}).get("sem_explicacao", [])
    por_arquivo, soltos = separar(faltas)
    if not por_arquivo and not soltos:
        return None
    n = len(por_arquivo)
    linhas = ["Cada função nova precisa de um comentário curto dizendo o que faz: em C/C++, um bloco `/** ... */` "
              "logo acima da função; em Python, uma frase entre `\"\"\"` logo abaixo do `def` e no topo do arquivo. "
              f"A mensagem pronta para a IA está em {PEDIR_CODIGO}.", "",
              "| Arquivo | O que falta explicar | |", "|---|---|---|"]
    for arquivo, itens in list(por_arquivo.items())[:15]:
        lista = ", ".join(f"{o_que_falta(texto)} (linha {linha})" for linha, texto in itens[:6])
        if len(itens) > 6:
            lista += f" e mais {len(itens) - 6}"
        linhas.append(f"| `{arquivo}` | {lista} | [editar]({link_edicao(repo, branch, arquivo, itens[0][0])}) |")
    if n > 15:
        linhas.append(f"| e mais {n - 15} arquivos | | |")
    linhas += [f"- {s}" for s in soltos[:5]]
    if n > 3:
        linhas += ["", f"**São {n} arquivos: dá para enviar todos de uma vez.** Peça à IA a explicação de todos "
                   "juntos. Se a IA salvou os arquivos na pasta do projeto no seu computador, abra o "
                   f"[envio de arquivos na branch `{branch}`]({link_envio(repo, branch)}), arraste para a página as "
                   "pastas do projeto e clique em **Commit changes**: os arquivos com o mesmo caminho são "
                   "substituídos. Se preferir, use os links da tabela, um arquivo por vez."]
    return (f"Explicar o código ({n} arquivo{'s' if n != 1 else ''})", linhas)


def secao_erros(dados, repo, branch):
    """Monta a seção dos erros que impedem o código de rodar (Python) e dos erros graves do cppcheck.

    Args:
        dados: Conteúdo de ``codigo.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        ``(título, linhas)`` ou ``None`` se não houver erro.
    """
    dados = dados or {}
    erros = ((dados.get("python") or {}).get("erros_que_impedem_rodar", [])
             + (dados.get("codigo_novo") or {}).get("erros_cppcheck", []))
    por_arquivo, soltos = separar(erros)
    if not por_arquivo and not soltos:
        return None
    linhas = ["Corrija a linha indicada; se não souber o que mudar, cole o arquivo na IA junto com a frase do erro.",
              "", "| Arquivo | Linha | O que é | |", "|---|---|---|---|"]
    total = 0
    for arquivo, itens in por_arquivo.items():
        for linha, texto in itens:
            total += 1
            if total <= 15:
                linhas.append(f"| `{arquivo}` | {linha} | {traduzir_erro(texto)} | "
                              f"[editar]({link_edicao(repo, branch, arquivo, linha)}) |")
    linhas += [f"- {s}" for s in soltos[:5]]
    total += len(soltos)
    return (f"Erros que impedem o código de rodar ({total})", linhas)


def recomendacoes(checklist, repo, branch):
    """Lista o que é recomendado mas não impede juntar: lacunas em seções recomendadas e arquivos de exemplo.

    Args:
        checklist: Conteúdo de ``checklist.json``.
        repo: Nome completo do repositório.
        branch: Branch do pull request.

    Returns:
        Linhas em Markdown, ou lista vazia.
    """
    linhas = []
    lacunas = (checklist or {}).get("lacunas_recomendadas") or []
    if lacunas:
        links = ", ".join(f"[{lacuna['secao']}]({link_edicao(repo, branch, 'README.md', lacuna['linha'])})"
                          for lacuna in lacunas)
        linhas += ["", f"- **README com [PREENCHER] em {len(lacunas)} seç{'ões' if len(lacunas) > 1 else 'ão'}**: "
                   f"{links}. Complete o que souber; se uma seção não se aplica ao projeto, apague a seção inteira."]
    exemplos = (checklist or {}).get("exemplos_do_modelo") or []
    if exemplos:
        links = ", ".join(f"[`{arquivo}`]({link_apagar(repo, branch, arquivo)})" for arquivo in exemplos)
        linhas += ["", "- **Arquivos de exemplo do modelo**: se o seu projeto não usa, apague-os, para que a IA e "
                   "quem chegar depois não confundam com o seu código. Clique em cada um e confirme em "
                   f"**Commit changes**: {links}."]
    return ["#### Recomendado (não impede juntar)"] + linhas if linhas else []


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
    secoes = secoes_do_checklist(checklist, repo, branch)
    secoes += [s for s in (secao_explicacao(codigo, repo, branch), secao_erros(codigo, repo, branch)) if s]
    extra = recomendacoes(checklist, repo, branch)
    rodape = ["", f"<sub>Este aviso é da verificação do LARA e se atualiza a cada envio. Regras e exemplos: "
              f"[lara-unb.github.io]({SITE}).</sub>"]
    if checklist is None and codigo is None:
        return "\n".join([MARCA, "### Verificação do LARA", "",
                          "Não consegui ler o resultado desta vez. Clique em **Details** ao lado da verificação "
                          "para ver o motivo."] + rodape)
    if not secoes:
        return "\n".join([MARCA, "### Verificação do LARA: tudo certo", "",
                          "Pode juntar: clique em **Merge pull request** e depois em **Confirm merge**."]
                         + ([""] + extra if extra else []) + rodape)
    n = len(secoes)
    cabeca = [MARCA, f"### Verificação do LARA: falta{'m' if n > 1 else ''} {n} coisa{'s' if n > 1 else ''} "
              "para juntar", "",
              "Dá para corrigir tudo pelo navegador, nos links abaixo: eles já abrem o arquivo na sua branch. Ao "
              f"salvar, clique em **Commit changes** e deixe marcado *Commit directly to the `{branch}` branch*. A "
              "verificação roda de novo sozinha em um ou dois minutos e este aviso se atualiza."]
    corpo = []
    for numero, (titulo, linhas) in enumerate(secoes, 1):
        corpo += ["", f"#### {numero}. {titulo}", ""] + linhas
    return "\n".join(cabeca + corpo + ([""] + extra if extra else []) + rodape)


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
