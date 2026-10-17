import sqlite3

import pytest

from support.runner import assert_same_result, run_query


def test_run_query_returns_list_of_dicts():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE t (a INTEGER, b TEXT)")
    conn.execute("INSERT INTO t VALUES (1, 'x'), (2, 'y')")

    result = run_query(conn, "SELECT a, b FROM t ORDER BY a")

    assert result == [{"a": 1, "b": "x"}, {"a": 2, "b": "y"}]
    assert all(type(row) is dict for row in result)


def test_run_query_raises_clear_error_for_invalid_sql():
    conn = sqlite3.connect(":memory:")

    with pytest.raises(sqlite3.OperationalError) as excinfo:
        run_query(conn, "-- escreva sua query aqui")

    # Erro precisa ser legível para quem está aprendendo, não um crash opaco
    # (nem um silencioso "0 linhas", que é o que o sqlite3 devolve por padrão).
    assert "query" in str(excinfo.value).lower()


def test_assert_same_result_passes_when_rows_match_unordered():
    actual = [{"a": 2}, {"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar


def test_assert_same_result_fails_when_rows_differ():
    actual = [{"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    with pytest.raises(AssertionError):
        assert_same_result(actual, expected, ordered=False)


def test_assert_same_result_respects_order_when_ordered_true():
    actual = [{"a": 2}, {"a": 1}]
    expected = [{"a": 1}, {"a": 2}]

    with pytest.raises(AssertionError):
        assert_same_result(actual, expected, ordered=True)


def test_assert_same_result_is_case_insensitive_on_column_names():
    actual = [{"Nome": "Ana"}]
    expected = [{"nome": "Ana"}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar

    # Só os nomes de coluna são normalizados; os valores continuam sensíveis a caixa.
    with pytest.raises(AssertionError):
        assert_same_result([{"nome": "ana"}], [{"nome": "Ana"}], ordered=False)


def test_assert_same_result_treats_int_and_float_as_equal():
    actual = [{"total": 10}]
    expected = [{"total": 10.0}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar

    # A equivalência int/float também precisa valer com várias linhas sem ordem
    # definida (ex.: SUM que dá inteiro em uma linha e fracionário em outra).
    assert_same_result(
        [{"total": 1}, {"total": 1.5}],
        [{"total": 1.0}, {"total": 1.5}],
        ordered=False,
    )


def test_assert_same_result_treats_bool_and_int_as_equal():
    # Em Python, True == 1 e False == 0, e a comparação final de linhas usa ==.
    # A ordenação interna precisa concordar com isso, senão linhas equivalentes
    # não se emparelham e a comparação falha sem motivo.
    assert_same_result([{"ativo": True}], [{"ativo": 1}], ordered=False)

    assert_same_result(
        [{"ativo": True}, {"ativo": 0}],
        [{"ativo": 1}, {"ativo": False}],
        ordered=False,
    )

    # Mas True e 0 continuam diferentes.
    with pytest.raises(AssertionError):
        assert_same_result([{"ativo": True}], [{"ativo": 0}], ordered=False)


def test_assert_same_result_handles_null_values():
    actual = [{"apelido": None}]
    expected = [{"apelido": None}]

    assert_same_result(actual, expected, ordered=False)  # não deve levantar

    # NULL não é equivalente a texto nem a string vazia.
    with pytest.raises(AssertionError):
        assert_same_result([{"apelido": None}], [{"apelido": "Aninha"}], ordered=False)
    with pytest.raises(AssertionError):
        assert_same_result([{"apelido": None}], [{"apelido": ""}], ordered=False)

    # Linhas com NULL precisam casar mesmo vindo em outra ordem.
    assert_same_result(
        [{"apelido": None}, {"apelido": ""}],
        [{"apelido": ""}, {"apelido": None}],
        ordered=False,
    )
