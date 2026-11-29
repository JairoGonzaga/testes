"""Testes de regressão para by_length.

Fixam o comportamento atual da função. Qualquer mudança que altere
o resultado para essas entradas fará o teste correspondente falhar.
"""

import pytest

from alvo import by_length


# ---------------------------------------------------------------------------
# R1 — Regra principal: filtrar 1..9, ordenar, inverter e converter para nomes
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring_ordenacao_inversao_e_conversao():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_da_docstring_com_numeros_estranhos():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_vazio_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_todos_os_digitos_de_um_a_nove_em_ordem_reversa():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_todos_os_digitos_embaralhados_produzem_mesmo_resultado():
    arr = [5, 9, 1, 7, 3, 8, 2, 6, 4]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_ordem_de_saida_e_decrescente_pelo_valor_numerico():
    arr = [3, 1, 2]
    assert by_length(arr) == ["Three", "Two", "One"]


def test_r1_valores_repetidos_sao_todos_mantidos():
    arr = [4, 4, 4]
    assert by_length(arr) == ["Four", "Four", "Four"]


def test_r1_resultado_e_lista_de_strings():
    result = by_length([1, 2])
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)


def test_r1_nao_modifica_a_lista_de_entrada():
    arr = [2, 1, 3]
    original = list(arr)
    by_length(arr)
    assert arr == original


# ---------------------------------------------------------------------------
# R1 — Valores-limite do intervalo 1..9
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_1_e_convertido():
    assert by_length([1]) == ["One"]


def test_r1_limite_superior_9_e_convertido():
    assert by_length([9]) == ["Nine"]


def test_r1_abaixo_do_limite_inferior_0_e_ignorado():
    assert by_length([0]) == []


def test_r1_acima_do_limite_superior_10_e_ignorado():
    assert by_length([10]) == []


def test_r1_limites_combinados_com_valores_fora_do_intervalo():
    assert by_length([0, 1, 9, 10]) == ["Nine", "One"]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / "números estranhos" são ignoradas
# ---------------------------------------------------------------------------

def test_r1_negativos_sao_ignorados():
    assert by_length([-1, -5, -9]) == []


def test_r1_negativo_de_valor_valido_e_ignorado():
    assert by_length([-1, 1]) == ["One"]


def test_r1_numeros_grandes_sao_ignorados():
    assert by_length([55, 100, 1000]) == []


def test_r1_so_numeros_estranhos_retorna_vazio():
    assert by_length([0, -3, 42]) == []


def test_r1_floats_sao_ignorados_por_nao_estarem_no_dicionario():
    assert by_length([1.0, 2.0]) == ["Two", "One"]


def test_r1_float_nao_inteiro_e_ignorado():
    assert by_length([2.5, 1]) == ["One"]


def test_r1_string_numerica_e_ignorada():
    assert by_length(["1", "2"]) == []


def test_r1_none_e_ignorado_sem_quebrar():
    assert by_length([None, 1]) == ["One"]


def test_r1_booleanos_true_e_false_sao_tratados_como_1_e_0():
    # True == 1 e hash(True) == hash(1): o dicionário os encontra como "One".
    assert by_length([True, False]) == ["One"]


def test_r1_lista_com_apenas_um_elemento_invalido_retorna_vazio():
    assert by_length([0]) == []


# ---------------------------------------------------------------------------
# Caminhos de controle (laço / try-except / retorno)
# ---------------------------------------------------------------------------

def test_caminho_laco_vazio_nao_entra_no_corpo():
    assert by_length([]) == []


def test_caminho_try_sucesso_para_todos_os_elementos():
    assert by_length([1, 2, 3]) == ["Three", "Two", "One"]


def test_caminho_except_para_todos_os_elementos_invalidos():
    assert by_length([0, 11, -2]) == []


def test_caminho_misto_try_e_except_alternados():
    assert by_length([1, 0, 2, 11, 3]) == ["Three", "Two", "One"]


def test_caminho_elemento_unico_valido():
    assert by_length([7]) == ["Seven"]


def test_caminho_elemento_unico_invalido():
    assert by_length([7 + 10]) == []
