import pytest
from alvo import add_elements


# ---------------------------------------------------------------------------
# R1 - Soma dos elementos com no máximo dois dígitos, considerando apenas
#      os primeiros k elementos de arr.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: 21 + 3 = 24 (111 e 4000 têm mais de dois dígitos)
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_todos_elementos_de_um_digito_na_janela():
    assert add_elements([1, 2, 3, 4], 4) == 10


def test_r1_todos_elementos_com_dois_digitos_na_janela():
    assert add_elements([10, 20, 30], 3) == 60


def test_r1_apenas_elementos_com_mais_de_dois_digitos_resulta_zero():
    assert add_elements([100, 1000, 12345], 3) == 0


def test_r1_soma_de_elementos_negativos_com_no_maximo_dois_digitos():
    # str(-5) == "-5" tem len 2 -> incluído; str(-50) len 3 -> excluído
    assert add_elements([-5, -50, -9], 3) == -14


def test_r1_negativo_com_tres_caracteres_e_excluido():
    # str(-10) == "-10" tem len 3 -> excluído
    assert add_elements([-10, 5], 2) == 5


def test_r1_zero_e_incluido():
    assert add_elements([0, 0, 0], 3) == 0
    assert add_elements([0, 7, 0], 3) == 7


# ---------------------------------------------------------------------------
# R1 - Fatiamento: somente os primeiros k elementos são considerados.
# ---------------------------------------------------------------------------

def test_r1_k_igual_a_1_considera_somente_primeiro_elemento():
    assert add_elements([5, 6, 7], 1) == 5


def test_r1_k_igual_a_1_primeiro_elemento_muito_grande_resulta_zero():
    assert add_elements([111, 5, 6], 1) == 0


def test_r1_elementos_alem_de_k_sao_ignorados():
    # Apenas 21 e 3 estão nos quatro primeiros; 5..9 ficam fora da janela
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 2) == 21
    assert add_elements(arr, 3) == 24
    assert add_elements(arr, 4) == 24
    assert add_elements(arr, 5) == 29


def test_r1_k_igual_a_len_arr_considera_todo_o_array():
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, len(arr)) == 21 + 3 + 5 + 6 + 7 + 8 + 9


def test_r1_limite_superior_de_dois_digitos_incluido():
    # 99 tem exatamente 2 caracteres -> incluído
    assert add_elements([99], 1) == 99


def test_r1_limite_inferior_de_tres_digitos_excluido():
    # 100 tem exatamente 3 caracteres -> excluído
    assert add_elements([100], 1) == 0


def test_r1_fronteira_99_incluido_100_excluido_no_mesmo_array():
    assert add_elements([99, 100, 9, 10], 4) == 99 + 9 + 10


def test_r1_array_de_um_elemento_com_k_igual_a_um():
    assert add_elements([42], 1) == 42
    assert add_elements([420], 1) == 0


def test_r1_array_com_tamanho_maximo_100():
    arr = [1] * 100
    assert add_elements(arr, 100) == 100
    assert add_elements(arr, 50) == 50


def test_r1_array_tamanho_maximo_com_elementos_mistos():
    arr = [i if i % 2 == 0 else i * 100 for i in range(100)]
    esperado = sum(i for i in range(100) if i % 2 == 0)
    assert add_elements(arr, 100) == esperado


def test_r1_k_menor_que_len_com_elementos_fora_da_janela_grandes():
    arr = [1, 2, 3, 1000, 1000, 1000]
    assert add_elements(arr, 3) == 6
    assert add_elements(arr, 4) == 6


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas segundo as constraints (comportamento atual).
# ---------------------------------------------------------------------------

def test_r1_k_maior_que_len_arr_usa_fatia_sem_erro():
    # arr[:k] com k > len(arr) não levanta erro; considera o array inteiro
    assert add_elements([1, 2, 3], 10) == 6


def test_r1_k_zero_retorna_zero():
    # arr[:0] é vazio -> soma 0 (fora da constraint 1 <= k)
    assert add_elements([1, 2, 3], 0) == 0


def test_r1_k_negativo_fatia_do_fim():
    # arr[:-1] remove o último elemento -> [1, 2] -> soma 3
    assert add_elements([1, 2, 3], -1) == 3


def test_r1_array_vazio_retorna_zero():
    # Fora da constraint 1 <= len(arr), mas o comportamento atual é 0
    assert add_elements([], 1) == 0


def test_r1_k_negativo_maior_que_len_resulta_vazio():
    assert add_elements([1, 2, 3], -10) == 0
