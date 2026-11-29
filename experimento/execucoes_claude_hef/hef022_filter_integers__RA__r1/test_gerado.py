"""Testes de regressão para filter_integers.

Fixam o comportamento atual (em produção). Qualquer mudança que altere
o resultado de filter_integers deve fazer ao menos um destes testes falhar.
"""
import pytest
from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtrar somente inteiros, conforme exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_mistura_str_float_int():
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_docstring_exemplo_2_mistura_varios_tipos():
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_integers([]) == []


def test_r1_lista_so_com_inteiros_retorna_todos_na_mesma_ordem():
    assert filter_integers([3, 1, 2]) == [3, 1, 2]


def test_r1_lista_sem_inteiros_retorna_lista_vazia():
    assert filter_integers(['a', 3.14, None, {}, [], ()]) == []


def test_r1_preserva_ordem_original_com_intercalacao():
    assert filter_integers([10, 'x', 20, 3.0, 30, None, 40]) == [10, 20, 30, 40]


def test_r1_preserva_duplicatas():
    assert filter_integers([1, 1, 'a', 1]) == [1, 1, 1]


def test_r1_retorna_nova_lista_nao_altera_entrada():
    entrada = [1, 'a', 2]
    resultado = filter_integers(entrada)
    assert resultado == [1, 2]
    assert entrada == [1, 'a', 2]
    assert resultado is not entrada


# ---------------------------------------------------------------------------
# R1 — Valores-limite de inteiros (zero, negativos, grandes)
# ---------------------------------------------------------------------------

def test_r1_zero_e_considerado_inteiro():
    assert filter_integers([0]) == [0]


def test_r1_negativos_sao_inteiros():
    assert filter_integers([-1, -100, 0, 1]) == [-1, -100, 0, 1]


def test_r1_inteiro_grande_e_mantido():
    grande = 10 ** 30
    assert filter_integers([grande, 'x']) == [grande]


def test_r1_menos_um_limite_inferior_de_inteiro_negativo():
    assert filter_integers([-1]) == [-1]


def test_r1_um_limite_superior_de_inteiro_positivo():
    assert filter_integers([1]) == [1]


# ---------------------------------------------------------------------------
# R1 — Booleanos são subclasses de int em Python: comportamento atual os mantém
# ---------------------------------------------------------------------------

def test_r1_true_e_false_sao_mantidos_por_serem_subclasse_de_int():
    assert filter_integers([True, False]) == [True, False]


def test_r1_booleanos_misturados_com_inteiros():
    assert filter_integers([1, True, 'a', False, 0]) == [1, True, False, 0]


# ---------------------------------------------------------------------------
# R1 — Floats, strings, coleções e None são descartados
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_equivalente_e_descartado():
    assert filter_integers([1.0, 2.0]) == []


def test_r1_float_com_fracao_e_descartado():
    assert filter_integers([3.14, -0.5]) == []


def test_r1_string_numerica_e_descartada():
    assert filter_integers(['1', '42']) == []


def test_r1_none_e_descartado():
    assert filter_integers([None, 1, None]) == [1]


def test_r1_colecoes_sao_descartadas():
    assert filter_integers([[1], (2,), {3}, {'a': 4}]) == []


def test_r1_bytes_sao_descartados():
    assert filter_integers([b'1', 1]) == [1]


def test_r1_complexo_e_descartado():
    assert filter_integers([1 + 0j, 2]) == [2]


def test_r1_inteiro_dentro_de_colecao_nao_e_extraido():
    assert filter_integers([[1, 2], 3]) == [3]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / atípicas
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_tupla_iteravel_funciona():
    assert filter_integers((1, 'a', 2)) == [1, 2]


def test_r1_entrada_gerador_funciona():
    assert filter_integers(x for x in [1, 'a', 2]) == [1, 2]


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_integers(5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_integers(None)


def test_r1_string_como_entrada_itera_caracteres_e_retorna_vazio():
    assert filter_integers('123') == []


def test_r1_dict_como_entrada_itera_chaves():
    assert filter_integers({1: 'a', 'b': 2}) == [1]
