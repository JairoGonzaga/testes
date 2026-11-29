import pytest
from alvo import fruit_distribution


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_docstring_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_docstring_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_docstring_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# ---------------------------------------------------------------------------
# R1 - Caminho do laço: token não numérico é ignorado (if i.isdigit() falso)
# ---------------------------------------------------------------------------

def test_r1_tokens_nao_numericos_sao_ignorados():
    # "apples", "and", "oranges" não são dígitos e não entram na soma
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_somente_numeros_sem_palavras():
    # Cada token numérico é somado
    assert fruit_distribution("3 4", 10) == 3


# ---------------------------------------------------------------------------
# R1 - Caminho do if verdadeiro: tokens são convertidos com int()
# ---------------------------------------------------------------------------

def test_r1_inteiro_multiplos_digitos_convertido_corretamente():
    assert fruit_distribution("12 apples and 34 oranges", 100) == 54


def test_r1_zero_nas_duas_frutas():
    assert fruit_distribution("0 apples and 0 oranges", 7) == 7


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_n_zero_com_frutas_zero_resulta_zero():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_n_igual_a_soma_resulta_zero_mangas():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_n_menor_que_soma_resulta_negativo():
    # O código não valida: resultado negativo é o comportamento atual
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_n_um_acima_da_soma_resulta_um():
    assert fruit_distribution("5 apples and 6 oranges", 12) == 1


def test_r1_n_negativo_resulta_negativo():
    assert fruit_distribution("1 apples and 1 oranges", -5) == -7


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / bordas de string
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_n():
    # "".split(' ') -> [''] ; ''.isdigit() é False
    assert fruit_distribution("", 15) == 15


def test_r1_apenas_espacos_retorna_n():
    assert fruit_distribution("   ", 8) == 8


def test_r1_numero_negativo_nao_e_somado():
    # "-3".isdigit() é False, então o token é ignorado
    assert fruit_distribution("-3 apples and 2 oranges", 10) == 8


def test_r1_numero_decimal_nao_e_somado():
    # "2.5".isdigit() é False, então o token é ignorado
    assert fruit_distribution("2.5 apples and 2 oranges", 10) == 8


def test_r1_espacos_multiplos_geram_tokens_vazios_ignorados():
    # split(' ') com espaços duplos gera '' que é ignorado
    assert fruit_distribution("5  apples  and 6  oranges", 19) == 8


def test_r1_string_com_numero_isolado_sem_frutas():
    assert fruit_distribution("7", 10) == 3
