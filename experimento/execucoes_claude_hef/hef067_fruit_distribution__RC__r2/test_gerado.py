import pytest
from alvo import fruit_distribution


# R1 - Exemplos da docstring

def test_r1_exemplo_5_maças_6_laranjas_total_19():
    # 19 - 5 - 6 = 8
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_zero_maças_1_laranja_total_3():
    # 3 - 0 - 1 = 2
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maças_3_laranjas_total_100():
    # 100 - 2 - 3 = 95
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maças_1_laranja_total_120():
    # 120 - 100 - 1 = 19
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 - Caminho do laço: string sem nenhum dígito -> nenhum valor somado

def test_r1_sem_nenhum_numero_retorna_total():
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_string_vazia_retorna_total():
    assert fruit_distribution("", 7) == 7


# R1 - Caminho do if (isdigit falso/verdadeiro) com tokens não numéricos

def test_r1_tokens_nao_numericos_sao_ignorados():
    assert fruit_distribution("mango mango mango", 5) == 5


def test_r1_somente_numeros_sem_palavras():
    # 4 + 6 = 10 somados; 20 - 10 = 10
    assert fruit_distribution("4 6", 20) == 10


def test_r1_numero_negativo_nao_e_digito_e_e_ignorado():
    # "-3".isdigit() é False, então não é somado
    assert fruit_distribution("-3 apples", 10) == 10


def test_r1_numero_decimal_nao_e_digito_e_e_ignorado():
    # "2.5".isdigit() é False, então não é somado
    assert fruit_distribution("2.5 apples", 10) == 10


# R1 - Valores-limite de contagem

def test_r1_total_igual_a_soma_resulta_zero():
    # 5 + 6 = 11; 11 - 11 = 0
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_total_menor_que_soma_resulta_negativo():
    # 5 + 6 = 11; 10 - 11 = -1
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_total_zero_com_quantidades_zero():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_total_zero_com_quantidades_positivas_resulta_negativo():
    assert fruit_distribution("1 apples and 1 oranges", 0) == -2


def test_r1_total_negativo_e_repassado_para_subtracao():
    assert fruit_distribution("1 apples", -5) == -6


# R1 - Dígitos múltiplos e zeros à esquerda (isdigit + int)

def test_r1_zeros_a_esquerda_sao_convertidos_para_int():
    # int("007") == 7; 20 - 7 = 13
    assert fruit_distribution("007 apples", 20) == 13


def test_r1_numeros_grandes():
    assert fruit_distribution("1000000 apples and 2000000 oranges", 5000000) == 2000000


# R1 - Espaços múltiplos: split(' ') gera tokens vazios, que não são dígitos

def test_r1_espacos_multiplos_entre_tokens():
    # tokens vazios são ignorados por isdigit(); 3 + 4 = 7; 10 - 7 = 3
    assert fruit_distribution("3  apples   and 4", 10) == 3


def test_r1_string_apenas_espacos():
    assert fruit_distribution("   ", 9) == 9


def test_r1_espaco_no_inicio_e_fim_da_string():
    assert fruit_distribution(" 5 apples and 6 oranges ", 19) == 8


# R1 - Tipos de entrada inválidos (comportamento atual: propaga exceção)

def test_r1_n_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples and 6 oranges", "19")


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples", None)


def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_s_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(123, 10)
