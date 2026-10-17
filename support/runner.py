"""Execução de queries SQL e comparação de resultados para os desafios.

Duas funções públicas:

- ``run_query(conn, sql_text)``: roda a query e devolve as linhas como
  ``list[dict]``.
- ``assert_same_result(actual, expected, ordered=False)``: compara o resultado
  obtido com o esperado e levanta ``AssertionError`` com uma mensagem legível
  quando divergem.
"""

import sqlite3

_EMPTY_QUERY_MESSAGE = (
    "A query não devolveu nenhuma coluna. "
    "Escreva um SELECT válido no arquivo do desafio "
    "(ele parece estar vazio ou só com comentários)."
)


def run_query(conn: sqlite3.Connection, sql_text: str) -> list[dict]:
    """Executa ``sql_text`` em ``conn`` e devolve as linhas como dicionários.

    Levanta ``sqlite3.OperationalError`` quando o texto não contém um comando
    que produza colunas — caso de arquivo vazio ou só com comentários, que o
    ``sqlite3`` aceitaria em silêncio devolvendo zero linhas.
    """
    cursor = conn.cursor()
    cursor.row_factory = sqlite3.Row
    try:
        cursor.execute(sql_text)
        if cursor.description is None:
            raise sqlite3.OperationalError(_EMPTY_QUERY_MESSAGE)
        return [dict(row) for row in cursor.fetchall()]
    finally:
        cursor.close()


def _normalize_row(row: dict) -> dict:
    """Devolve a linha com os nomes de coluna em minúsculas.

    Só as chaves são normalizadas: os valores seguem comparados como vieram.
    """
    return {str(key).lower(): value for key, value in row.items()}


def _value_sort_key(value) -> tuple[str, object]:
    """Chave de ordenação estável e comparável entre tipos diferentes.

    Números inteiros e de ponto flutuante caem no mesmo grupo (``"num"``) para
    que ``10`` e ``10.0`` ordenem na mesma posição; o prefixo de tipo evita
    comparar ``str`` com ``float``. ``bool`` entra no mesmo grupo numérico de
    propósito: a comparação final usa ``==``, e em Python ``True == 1`` e
    ``False == 0`` — se a ordenação separasse os dois, linhas equivalentes não
    se emparelhariam e a comparação falharia sem motivo.
    """
    if value is None:
        return ("null", "")
    if isinstance(value, (int, float)):
        return ("num", float(value))
    if isinstance(value, (bytes, bytearray)):
        return ("bytes", bytes(value).hex())
    return ("str", str(value))


def _row_sort_key(row: dict) -> tuple:
    return tuple(sorted((key, _value_sort_key(value)) for key, value in row.items()))


def assert_same_result(
    actual: list[dict], expected: list[dict], ordered: bool = False
) -> None:
    """Falha com ``AssertionError`` se ``actual`` não equivale a ``expected``.

    Nomes de coluna são comparados sem diferenciar maiúsculas de minúsculas e
    ``10`` equivale a ``10.0``. Com ``ordered=False`` (padrão) a ordem das
    linhas é irrelevante; com ``ordered=True`` ela também precisa bater.
    """
    norm_actual = [_normalize_row(row) for row in actual]
    norm_expected = [_normalize_row(row) for row in expected]

    if ordered:
        matches = norm_actual == norm_expected
    else:
        matches = sorted(norm_actual, key=_row_sort_key) == sorted(
            norm_expected, key=_row_sort_key
        )

    if not matches:
        raise AssertionError(_diff_message(norm_actual, norm_expected))


def _diff_message(actual: list[dict], expected: list[dict]) -> str:
    lines = ["Resultado da sua query não bate com o esperado.", "", "Esperado:"]
    lines.extend(f"  {row}" for row in expected)
    lines.append("")
    lines.append("Obtido:")
    lines.extend(f"  {row}" for row in actual)
    return "\n".join(lines)
