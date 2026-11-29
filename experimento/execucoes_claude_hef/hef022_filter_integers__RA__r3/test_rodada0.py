"""Testes de regressão para filter_integers.

Fixam o comportamento atual da função (em produção). Qualquer mudança que
altere o resultado para essas entradas fará o teste falhar.
"""
import pytest
from typing import List, Any

from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtrar apenas inteiros (conforme docstring)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_mistura_com_float_e_str():
    # Exemplo da docstring: ['a', 3.14, 5] -> [5]
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_exemplo_docstring_mistura_com_colecoes():
    # Exemplo da docstring: [1, 2, 3, 'abc', {}, []] -> [1, 2, 3]
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_integers([]) == []


def test_r1_somente_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_nenhum_inteiro_retorna_lista_vazia():
    assert filter_integers(['a', 'b', 1.5, None, [], {}]) == []


def test_r1_preserva_ordem_original():
    assert filter_integers([5, 'x', 1, 'y', 3]) == [5, 1, 3]


def test_r1_preserva_duplicatas():
    assert filter_integers([2, 2, 'a', 2]) == [2, 2, 2]


def test_r1_retorna_nova_lista_e_nao_modifica_entrada():
    entrada = [1, 'a', 2]
    copia = list(entrada)
    resultado = filter_integers(entrada)
    assert resultado == [1, 2]
    assert entrada == copia
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Valores-limite de inteiros (zero, negativos, grandes)
# ---------------------------------------------------------------------------

def test_r1_zero_e_incluido():
    assert filter_integers([0]) == [0]


def test_r1_negativos_sao_incluidos():
    assert filter_integers([-1, -100, 'a']) == [-1, -100]


def test_r1_inteiro_muito_grande_e_incluido():
    grande = 10 ** 30
    assert filter_integers([grande, 'x']) == [grande]


def test_r1_limites_de_zero_e_um_lado_a_lado():
    # Valores ao redor do zero, para fixar o comportamento nas fronteiras
    assert filter_integers([-1, 0, 1]) == [-1, 0, 1]


# ---------------------------------------------------------------------------
# R1 — Tipos que NÃO são inteiros mas se relacionam com int
# ---------------------------------------------------------------------------

def test_r1_booleanos_sao_incluidos_pois_sao_subclasse_de_int():
    # isinstance(True, int) é True: o código atual mantém os booleanos
    assert filter_integers([True, False, 'a']) == [True, False]


def test_r1_float_inteiro_nao_e_incluido():
    # 5.0 é float, mesmo sendo numericamente inteiro
    assert filter_integers([5.0, 5]) == [5]


def test_r1_string_numerica_nao_e_incluida():
    assert filter_integers(['5', 5]) == [5]


def test_r1_bool_e_int_sao_mantidos_com_valor_original():
    resultado = filter_integers([True, 1])
    assert resultado == [True, 1]
    assert resultado[0] is True


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / valores falsy que não são inteiros
# ---------------------------------------------------------------------------

def test_r1_none_nao_e_incluido():
    assert filter_integers([None, 1]) == [1]


def test_r1_valores_falsy_nao_inteiros_sao_descartados():
    assert filter_integers(['', [], {}, 0.0, None]) == []


def test_r1_zero_inteiro_falsy_e_mantido():
    # 0 é falsy, porém é inteiro: deve ser mantido
    assert filter_integers([0, '', 0.0]) == [0]


def test_r1_tupla_e_set_nao_sao_incluidos():
    assert filter_integers([(1,), {2}, frozenset([3]), 4]) == [4]


def test_r1_bytes_nao_sao_incluidos():
    assert filter_integers([b'1', 1]) == [1]


def test_r1_objeto_customizado_nao_inteiro_e_descartado():
    class NaoInteiro:
        pass

    objeto = NaoInteiro()
    assert filter_integers([objeto, 7]) == [7]


# ---------------------------------------------------------------------------
# Entrada: tipos de iterável aceitos pela implementação
# ---------------------------------------------------------------------------

def test_r1_aceita_tupla_como_iteravel():
    assert filter_integers((1, 'a', 2)) == [1, 2]


def test_r1_aceita_range_como_iteravel():
    assert filter_integers(range(3)) == [0, 1, 2]


def test_r1_aceita_gerador_como_iteravel():
    gerador = (x for x in [1, 'a', 2])
    assert filter_integers(gerador) == [1, 2]
