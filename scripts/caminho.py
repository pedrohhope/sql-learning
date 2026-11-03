"""Quebra uma query SELECT nas etapas lógicas de execução, para visualização.

A ordem em que o banco "pensa" uma query não é a ordem em que ela é escrita:

    WITH (CTEs) → FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT

`etapas(sql)` devolve, para cada etapa, uma query SQL que mostra os dados
naquele ponto do caminho. É uma heurística (não um parser completo de SQL):
quando não dá para isolar uma etapa, ela simplesmente não aparece e o
resultado final continua sendo mostrado.
"""

import re

_JOIN_MODIFIERS = {"LEFT", "RIGHT", "FULL", "INNER", "CROSS", "NATURAL", "OUTER"}
_COMPOUND = {"UNION", "EXCEPT", "INTERSECT"}


def limpar(sql: str) -> str:
    """Remove comentários (fora de strings) e o `;` final."""
    out, i, n = [], 0, len(sql)
    while i < n:
        c = sql[i]
        if c in "'\"`[":
            fim = {"'": "'", '"': '"', "`": "`", "[": "]"}[c]
            j = i + 1
            while j < n:
                if sql[j] == fim:
                    if fim in "'\"" and j + 1 < n and sql[j + 1] == fim:
                        j += 2
                        continue
                    break
                j += 1
            out.append(sql[i:j + 1])
            i = j + 1
        elif sql.startswith("--", i):
            j = sql.find("\n", i)
            i = n if j == -1 else j
        elif sql.startswith("/*", i):
            j = sql.find("*/", i + 2)
            i = n if j == -1 else j + 2
        else:
            out.append(c)
            i += 1
    return "".join(out).strip().rstrip(";").strip()


def _palavras_topo(sql: str) -> list[tuple[int, str]]:
    """Palavras fora de parênteses e de strings, com a posição de início."""
    res, i, n, prof = [], 0, len(sql), 0
    while i < n:
        c = sql[i]
        if c in "'\"`[":
            fim = {"'": "'", '"': '"', "`": "`", "[": "]"}[c]
            j = i + 1
            while j < n and sql[j] != fim:
                j += 1
            i = j + 1
        elif c == "(":
            prof += 1
            i += 1
        elif c == ")":
            prof -= 1
            i += 1
        elif c.isalpha() or c == "_":
            j = i
            while j < n and (sql[j].isalnum() or sql[j] == "_"):
                j += 1
            if prof == 0:
                res.append((i, sql[i:j].upper()))
            i = j
        else:
            i += 1
    return res


def separar(sql: str) -> dict | None:
    """Separa a query em partes. Devolve None se o formato não for suportado."""
    sql = limpar(sql)
    palavras = _palavras_topo(sql)
    nomes = [w for _, w in palavras]
    if not nomes or nomes[0] not in ("SELECT", "WITH") or _COMPOUND & set(nomes):
        return None

    # o SELECT principal é o primeiro SELECT fora de parênteses
    idx_select = nomes.index("SELECT") if "SELECT" in nomes else None
    if idx_select is None:
        return None
    pos_select = palavras[idx_select][0]
    prefixo = sql[:pos_select]
    ctes = []
    if nomes[0] == "WITH":
        cab = palavras[:idx_select]
        for k, (_, w) in enumerate(cab[:-1]):
            if cab[k + 1][1] == "AS" and w not in ("WITH", "RECURSIVE", "AS"):
                ctes.append(sql[cab[k][0]:cab[k][0] + len(w)])

    # início de cada cláusula depois do SELECT principal
    inicios: list[tuple[int, str]] = []
    k = idx_select + 1
    while k < len(palavras):
        pos, w = palavras[k]
        prox = palavras[k + 1][1] if k + 1 < len(palavras) else ""
        if w in ("FROM", "WHERE", "HAVING", "LIMIT", "WINDOW"):
            inicios.append((pos, w))
        elif w in ("GROUP", "ORDER") and prox == "BY":
            inicios.append((pos, w))
            k += 1
        elif w == "JOIN" or (w in _JOIN_MODIFIERS and prox in _JOIN_MODIFIERS | {"JOIN"}):
            inicios.append((pos, "JOIN"))
            while k < len(palavras) and palavras[k][1] != "JOIN":
                k += 1
        k += 1
    if not inicios or inicios[0][1] != "FROM":
        return None

    def trecho(a: int, b: int | None) -> str:
        return sql[a:b].strip()

    partes = {"prefixo": prefixo, "ctes": ctes, "select": trecho(pos_select + 6, inicios[0][0]),
              "from": "", "joins": [], "where": "", "group": "", "having": "", "window": "",
              "order": "", "limit": "", "sql": sql}
    for i, (pos, w) in enumerate(inicios):
        fim = inicios[i + 1][0] if i + 1 < len(inicios) else None
        t = trecho(pos, fim)
        if w == "JOIN":
            partes["joins"].append(t)
        else:
            chave = {"FROM": "from", "WHERE": "where", "GROUP": "group", "HAVING": "having",
                     "WINDOW": "window", "ORDER": "order", "LIMIT": "limit"}[w]
            if partes[chave]:
                return None  # cláusula repetida: formato inesperado
            partes[chave] = t
    return partes


def etapas(sql: str) -> list[dict]:
    """Lista de etapas: {tipo, titulo, trecho, sql}. A última é sempre o resultado final."""
    p = separar(sql)
    final = limpar(sql)
    if p is None:
        return [{"tipo": "resultado", "titulo": "Resultado", "trecho": "", "sql": final, "final": True}]

    pre = p["prefixo"]
    out = []
    for nome in p["ctes"]:
        out.append({"tipo": "cte", "titulo": f"CTE {nome}", "trecho": "",
                    "sql": f"{pre}SELECT * FROM {nome}"})

    origem = p["from"]
    out.append({"tipo": "from", "titulo": "FROM", "trecho": p["from"], "sql": f"{pre}SELECT * {origem}"})
    for j in p["joins"]:
        origem = f"{origem}\n{j}"
        tipo_join = re.split(r"\bjoin\b", j, maxsplit=1, flags=re.I)[0].strip().upper() or "INNER"
        out.append({"tipo": "join", "titulo": f"{tipo_join} JOIN",
                    "trecho": j, "sql": f"{pre}SELECT * {origem}"})
    if p["where"]:
        origem = f"{origem}\n{p['where']}"
        out.append({"tipo": "where", "titulo": "WHERE", "trecho": p["where"], "sql": f"{pre}SELECT * {origem}"})

    janela = f"\n{p['window']}" if p["window"] else ""
    if p["group"]:
        origem = f"{origem}\n{p['group']}"
        out.append({"tipo": "group", "titulo": "GROUP BY + SELECT", "trecho": p["group"],
                    "sql": f"{pre}SELECT {p['select']}\n{origem}{janela}"})
        if p["having"]:
            origem = f"{origem}\n{p['having']}"
            out.append({"tipo": "having", "titulo": "HAVING", "trecho": p["having"],
                        "sql": f"{pre}SELECT {p['select']}\n{origem}{janela}"})
    else:
        out.append({"tipo": "select", "titulo": "SELECT", "trecho": "SELECT " + p["select"],
                    "sql": f"{pre}SELECT {p['select']}\n{origem}{janela}"})
    if p["order"]:
        out.append({"tipo": "order", "titulo": "ORDER BY", "trecho": p["order"],
                    "sql": f"{pre}SELECT {p['select']}\n{origem}{janela}\n{p['order']}"})
    if p["limit"]:
        out.append({"tipo": "limit", "titulo": "LIMIT", "trecho": p["limit"], "sql": final})
    # a última cláusula montada equivale à query inteira: ela já é o resultado
    if out[-1]["tipo"] in ("select", "group", "having", "order", "limit"):
        out[-1]["sql"] = final
    else:
        out.append({"tipo": "resultado", "titulo": "Resultado", "trecho": "", "sql": final})
    out[-1]["final"] = True
    for e in out:
        e["trecho"] = re.sub(r"\s+", " ", e["trecho"]).strip()
    return out
