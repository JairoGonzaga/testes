import pytest
from alvo import fruit_distribution


# R1 — exemplos da docstring

def test_r1_exemplo_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 — caminho: string sem nenhum número (nenhum item é dígito)

def test_r1_sem_numeros_retorna_total():
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_string_vazia_retorna_total():
    assert fruit_distribution("", 10) == 10


# R1 — caminho: laço/if com itens que são dígitos

def test_r1_somente_um_numero_na_string():
    assert fruit_distribution("7", 10) == 3


def test_r1_varios_numeros_somados():
    assert fruit_distribution("1 2 3 4", 20) == 10


def test_r1_numeros_com_zeros_a_esquerda():
    assert fruit_distribution("05 apples and 06 oranges", 19) == 8


def test_r1_numero_zero_isolado_nao_altera_resultado():
    assert fruit_distribution("0 apples and 0 oranges", 15) == 15


# R1 — valores-limite do total n

def test_r1_total_zero_resulta_em_zero_quando_sem_frutas():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_total_igual_a_soma_resulta_em_zero_mangas():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_total_menor_que_soma_resulta_em_negativo():
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_total_grande():
    assert fruit_distribution("1 apples and 1 oranges", 1000000) == 999998


# R1 — entradas de borda no separador de espaços

def test_r1_espacos_multiplos_entre_tokens_sao_ignorados():
    # split(' ') gera tokens vazios; isdigit() de "" é False, então são ignorados
    assert fruit_distribution("5  apples  and  6  oranges", 19) == 8


def test_r1_espaco_no_inicio_e_fim():
    assert fruit_distribution(" 5 apples and 6 oranges ", 19) == 8


# R1 — entradas que não são dígitos puros (isdigit() é False e são ignoradas)

def test_r1_numero_negativo_nao_e_somado():
    # "-5".isdigit() é False: o token é ignorado, nada é subtraído
    assert fruit_distribution("-5 apples", 10) == 10


def test_r1_numero_decimal_nao_e_somado():
    # "2.5".isdigit() é False: o token é ignorado
    assert fruit_distribution("2.5 apples", 10) == 10


def test_r1_token_misto_letra_e_digito_nao_e_somado():
    assert fruit_distribution("5a apples", 10) == 10


# R1 — entradas inválidas que causam erro

def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples and 6 oranges", None)


def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_s_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(5, 10)


def test_r1_n_string_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples and 6 oranges", "19")
