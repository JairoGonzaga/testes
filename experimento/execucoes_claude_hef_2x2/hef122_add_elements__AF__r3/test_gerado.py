import pytest
from alvo import add_elements


# R1 — Soma dos elementos com no máximo dois dígitos entre os primeiros k elementos

def test_r1_exemplo_da_docstring():
    # Exemplo oficial: primeiros 4 elementos são [111, 21, 3, 4000]; apenas 21 e 3 têm até 2 dígitos
    arr = [111, 21, 3, 4000, 5, 6, 7, 8, 9]
    assert add_elements(arr, 4) == 24


def test_r1_soma_todos_quando_k_igual_a_len():
    # Com k = len(arr), todos os elementos entram na soma
    arr = [1, 2, 3, 4, 5]
    assert add_elements(arr, 5) == 15


def test_r1_ignora_elementos_alem_de_k():
    # Elementos após a posição k não devem ser considerados, mesmo tendo até dois dígitos
    arr = [1, 2, 3, 10, 20]
    assert add_elements(arr, 3) == 6


def test_r1_k_igual_a_1_considera_apenas_primeiro_elemento():
    arr = [5, 50, 500]
    assert add_elements(arr, 1) == 5


def test_r1_k_igual_a_1_primeiro_com_tres_digitos_resulta_zero():
    # O único elemento considerado tem três dígitos, portanto nada é somado
    arr = [111, 2, 3]
    assert add_elements(arr, 1) == 0


def test_r1_nenhum_elemento_com_ate_dois_digitos_retorna_zero():
    arr = [100, 200, 300, 400]
    assert add_elements(arr, 4) == 0


def test_r1_fronteira_dois_digitos_incluido():
    # 99 tem exatamente dois dígitos e deve ser incluído
    arr = [99, 100]
    assert add_elements(arr, 2) == 99


def test_r1_fronteira_tres_digitos_excluido():
    # 100 tem três dígitos e deve ser excluído
    arr = [100, 5]
    assert add_elements(arr, 2) == 5


def test_r1_fronteira_um_digito_incluido():
    arr = [9, 10]
    assert add_elements(arr, 2) == 19


def test_r1_negativos_com_ate_dois_digitos_sao_somados():
    # Considerando o número de dígitos do valor absoluto: -10 e -99 têm até dois dígitos
    arr = [-10, -99, -100]
    assert add_elements(arr, 3) == -109


def test_r1_negativo_com_tres_digitos_excluido():
    arr = [-100, 7]
    assert add_elements(arr, 2) == 7


def test_r1_zero_tem_um_digito_e_e_somado():
    arr = [0, 111, 4]
    assert add_elements(arr, 3) == 4


def test_r1_lista_de_um_elemento_com_dois_digitos():
    assert add_elements([42], 1) == 42


def test_r1_lista_de_um_elemento_com_tres_digitos():
    assert add_elements([123], 1) == 0


def test_r1_limite_tamanho_maximo_100_elementos():
    # Constraint 1: len(arr) pode chegar a 100
    arr = [1] * 100
    assert add_elements(arr, 100) == 100


def test_r1_limite_tamanho_maximo_com_k_parcial():
    arr = [1] * 100
    assert add_elements(arr, 50) == 50


def test_r1_limite_tamanho_minimo_um_elemento_k_um():
    # Constraint 1 e 2: len(arr) = 1 e k = 1
    assert add_elements([7], 1) == 7
EOF
