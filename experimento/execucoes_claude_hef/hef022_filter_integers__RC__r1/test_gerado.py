"""Testes de regressão para filter_integers.

Fixam o comportamento atual (em produção) da função filter_integers.
Qualquer mudança futura que altere esse comportamento deve fazer os testes falharem.
"""
import pytest
from typing import List, Any

from alvo import filter_integers


# ---------------------------------------------------------------------------
# R1 — Filtra apenas inteiros da lista (exemplos da docstring)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_mantem_apenas_inteiro():
    # Exemplo da docstring: strings e floats são descartados
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_docstring_exemplo_2_mantem_inteiros_na_ordem():
    # Exemplo da docstring: descarta str, dict e list, preserva ordem
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


# ---------------------------------------------------------------------------
# R1 — Caminhos da compreensão de lista / isinstance
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho: laço executa zero vezes
    assert filter_integers([]) == []


def test_r1_lista_so_com_inteiros_retorna_todos():
    # Caminho: todo elemento satisfaz isinstance(x, int)
    assert filter_integers([1, 2, 3]) == [1, 2, 3]


def test_r1_lista_sem_inteiros_retorna_vazia():
    # Caminho: nenhum elemento satisfaz isinstance(x, int)
    assert filter_integers(['a', 'b', 3.5, None, [], {}]) == []


def test_r1_mistura_preserva_ordem_original():
    assert filter_integers([3, 'x', 1, 2.0, 2]) == [3, 1, 2]


def test_r1_elemento_nao_inteiro_e_descartado():
    # Caminho do "else" implícito: elemento não-int é omitido
    assert filter_integers(['5']) == []


# ---------------------------------------------------------------------------
# R1 — Valores-limite numéricos (int vs. float / bool)
# ---------------------------------------------------------------------------

def test_r1_float_com_valor_inteiro_e_descartado():
    # 5.0 é float, isinstance(5.0, int) é False
    assert filter_integers([5.0]) == []


def test_r1_float_nao_inteiro_e_descartado():
    assert filter_integers([5.5]) == []


def test_r1_bool_true_e_false_sao_mantidos_como_int():
    # bool é subclasse de int em Python: isinstance(True, int) é True.
    # Comportamento atual fixado: booleanos são mantidos.
    assert filter_integers([True, False]) == [True, False]


def test_r1_bool_misturado_com_inteiros():
    assert filter_integers([0, True, 1, False]) == [0, True, 1, False]


def test_r1_zero_e_mantido():
    # Limite inferior neutro
    assert filter_integers([0]) == [0]


def test_r1_inteiros_negativos_sao_mantidos():
    assert filter_integers([-1, -100, 0, 1]) == [-1, -100, 0, 1]


def test_r1_inteiros_grandes_sao_mantidos():
    big = 10 ** 30
    assert filter_integers([big, -big]) == [big, -big]


def test_r1_inteiro_limite_pequeno_e_grande_em_int():
    # Verifica valores-limite típicos de 64 bits e além
    values = [2**31 - 1, -(2**31), 2**63 - 1, -(2**63)]
    assert filter_integers(values) == values


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não-inteiros
# ---------------------------------------------------------------------------

def test_r1_none_dentro_da_lista_e_descartado():
    assert filter_integers([None, 1, None]) == [1]


def test_r1_string_numerica_e_descartada():
    assert filter_integers(['1', '2', 3]) == [3]


def test_r1_complex_e_descartado():
    assert filter_integers([1j, 2, 3+0j]) == [2]


def test_r1_bytes_e_descartado():
    assert filter_integers([b'1', 1]) == [1]


def test_r1_tuplas_e_sets_sao_descartados():
    assert filter_integers([(1,), {1}, frozenset({2}), 3]) == [3]


def test_r1_dict_e_list_aninhadas_sao_descartadas():
    # Não há achatamento: listas internas com inteiros não são extraídas
    assert filter_integers([[1, 2], {'a': 1}, 3]) == [3]


def test_r1_lista_de_listas_retorna_vazia():
    assert filter_integers([[1], [2], [3]]) == []


def test_r1_entrada_nao_modifica_lista_original():
    original = [1, 'a', 2]
    copia = list(original)
    filter_integers(original)
    assert original == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = filter_integers(entrada)
    assert resultado == entrada
    assert resultado is not entrada


def test_r1_inteiros_duplicados_sao_mantidos():
    assert filter_integers([1, 1, 'a', 1]) == [1, 1, 1]


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([], []),
        ([1], [1]),
        (['a'], []),
        ([1.0, 2], [2]),
        ([True, 'x'], [True]),
        ([None, 0, ''], [0]),
    ],
)
def test_r1_parametrizado_casos_mistos(entrada, esperado):
    assert filter_integers(entrada) == esperado
