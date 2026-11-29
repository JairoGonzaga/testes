import pytest

from alvo import monotonic


# ---------------------------------------------------------------------------
# R1 — Retorna True se os elementos forem monotonicamente crescentes ou
#      decrescentes; caso contrário, False.
# ---------------------------------------------------------------------------

# Exemplos da docstring


def test_r1_exemplo_docstring_crescente():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_docstring_nao_monotonica():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_docstring_decrescente():
    assert monotonic([4, 1, 0, -10]) is True


# Caminho: primeira condição verdadeira (l == sorted(l))


def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3, 4]) is True


def test_r1_crescente_com_valores_repetidos():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_todos_iguais_satisfaz_crescente():
    assert monotonic([5, 5, 5, 5]) is True


# Caminho: segunda condição verdadeira (l == sorted(l, reverse=True))


def test_r1_decrescente_estrito():
    assert monotonic([9, 7, 3, 1]) is True


def test_r1_decrescente_com_valores_repetidos():
    assert monotonic([9, 9, 4, 4, 0]) is True


# Caminho: nenhuma condição verdadeira -> return False


def test_r1_oscilante_sobe_e_desce():
    assert monotonic([1, 3, 2]) is False


def test_r1_oscilante_desce_e_sobe():
    assert monotonic([3, 1, 2]) is False


def test_r1_pico_no_meio():
    assert monotonic([1, 5, 2, 6, 3]) is False


# Valores-limite do tamanho da lista


def test_r1_lista_vazia_e_monotonica():
    # sorted([]) == [] -> primeira condição verdadeira
    assert monotonic([]) is True


def test_r1_um_elemento_e_monotonico():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais():
    assert monotonic([3, 3]) is True


# Valores-limite de comparação: quase monotônica falha


def test_r1_quase_crescente_com_uma_inversao_no_fim():
    assert monotonic([1, 2, 3, 4, 3]) is False


def test_r1_quase_decrescente_com_uma_inversao_no_inicio():
    assert monotonic([3, 4, 2, 1, 0]) is False


def test_r1_uma_inversao_minima_em_dois_elementos_nao_aplicavel():
    # Com dois elementos distintos, sempre há ordem crescente ou decrescente
    assert monotonic([10, -10]) is True


# Tipos de elementos e valores negativos / ponto flutuante


def test_r1_valores_negativos_crescentes():
    assert monotonic([-10, -5, 0, 5]) is True


def test_r1_valores_negativos_nao_monotonicos():
    assert monotonic([-10, 0, -5]) is False


def test_r1_valores_float_crescentes():
    assert monotonic([0.1, 0.2, 0.3]) is True


def test_r1_valores_float_nao_monotonicos():
    assert monotonic([0.1, 0.3, 0.2]) is False


def test_r1_misto_int_e_float_crescente():
    assert monotonic([1, 1.5, 2, 2.5]) is True


def test_r1_strings_crescentes_em_ordem_lexicografica():
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_nao_monotonicas():
    assert monotonic(["a", "c", "b"]) is False


def test_r1_tipos_incomparaveis_levantam_excecao():
    # sorted([1, "a"]) levanta TypeError; o código não trata essa entrada
    with pytest.raises(TypeError):
        monotonic([1, "a"])


def test_r1_none_na_lista_levanta_excecao():
    with pytest.raises(TypeError):
        monotonic([1, None, 2])


def test_r1_entrada_nao_lista_tupla_levanta_erro_na_comparacao_ou_sorted():
    # Tupla: sorted funciona, mas tupla != lista, logo ambas as condições são
    # falsas para tuplas (comparação list == tuple é sempre False)
    assert monotonic((1, 2, 3)) is False


def test_r1_entrada_none_levanta_excecao():
    with pytest.raises(TypeError):
        monotonic(None)
