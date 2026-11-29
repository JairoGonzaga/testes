import pytest
from alvo import add_elements


# R1 — Soma dos elementos com no máximo dois dígitos entre os primeiros k elementos


def test_r1_exemplo_da_docstring():
    # Exemplo oficial: primeiros 4 elementos são [111, 21, 3, 4000];
    # apenas 21 e 3 têm no máximo dois dígitos -> 24
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_apenas_elementos_dentro_de_k_sao_considerados():
    # Elementos após a posição k não devem ser somados
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 2) == 3  # apenas 1 + 2


def test_r1_k_igual_a_1_considera_somente_primeiro_elemento():
    arr = [7, 8, 9]
    assert add_elements(arr, 1) == 7


def test_r1_k_igual_a_len_considera_todo_o_array():
    arr = [5, 100, 7, 1000]  # 5 + 7 (100 tem 3 dígitos, 1000 tem 4)
    assert add_elements(arr, len(arr)) == 12


def test_r1_nenhum_elemento_com_at_most_dois_digitos_retorna_zero():
    arr = [100, 200, 999, 1000]
    assert add_elements(arr, 4) == 0


def test_r1_todos_elementos_com_no_maximo_dois_digitos():
    arr = [1, 10, 99, 42]
    assert add_elements(arr, 4) == 1 + 10 + 99 + 42


# Valores-limite de dígitos: 9 (1 dígito), 10 (2 dígitos), 99 (2 dígitos), 100 (3 dígitos)

def test_r1_fronteira_inferior_dois_digitos_inclui_10():
    arr = [10, 100]
    assert add_elements(arr, 2) == 10


def test_r1_fronteira_superior_dois_digitos_inclui_99():
    arr = [99, 100]
    assert add_elements(arr, 2) == 99


def test_r1_fronteira_tres_digitos_exclui_100():
    arr = [100]
    assert add_elements(arr, 1) == 0


# Valores negativos: o número de dígitos considera o valor absoluto

def test_r1_negativos_com_no_maximo_dois_digitos_sao_somados():
    arr = [-5, -42, -99]
    assert add_elements(arr, 3) == -5 + -42 + -99


def test_r1_negativos_com_tres_digitos_sao_excluidos():
    arr = [-100, -7]
    assert add_elements(arr, 2) == -7


def test_r1_zero_tem_um_digito_e_e_somado():
    arr = [0, 500, 0]
    assert add_elements(arr, 3) == 0


# Constraints: 1 <= len(arr) <= 100 e 1 <= k <= len(arr)

def test_r1_array_de_tamanho_minimo_um_elemento():
    assert add_elements([42], 1) == 42


def test_r1_array_de_tamanho_maximo_100_elementos():
    arr = [1] * 100
    assert add_elements(arr, 100) == 100


def test_r1_array_de_tamanho_maximo_com_k_parcial():
    arr = [2] * 100
    assert add_elements(arr, 50) == 100
</br>
