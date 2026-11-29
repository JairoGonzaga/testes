import pytest
from alvo import fruit_distribution


# R1 - Exemplos da docstring

def test_r1_exemplo_5_maças_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_maças_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maças_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maças_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 - Caminhos do código: laço sobre split(' '), filtro isdigit(), soma e subtração

def test_r1_sem_nenhum_numero_no_texto_retorna_total():
    # Nenhum token é dígito: lis fica vazio, sum = 0
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_string_vazia_retorna_total():
    # "".split(' ') -> [''] ; '' não é dígito
    assert fruit_distribution("", 7) == 7


def test_r1_apenas_numeros_sem_palavras():
    assert fruit_distribution("3 4", 10) == 3


def test_r1_so_maças_sem_laranjas():
    assert fruit_distribution("4 apples", 10) == 6


def test_r1_so_laranjas_sem_maças():
    assert fruit_distribution("4 oranges", 10) == 6


def test_r1_numero_zero_nao_altera_resultado():
    assert fruit_distribution("0 apples and 0 oranges", 5) == 5


def test_r1_total_zero_resulta_em_negativo_quando_ha_frutas():
    # Limite: n = 0 com frutas presentes -> resultado negativo (comportamento atual)
    assert fruit_distribution("1 apples and 1 oranges", 0) == -2


def test_r1_total_zero_sem_frutas():
    assert fruit_distribution("", 0) == 0


def test_r1_total_menor_que_soma_resulta_em_negativo():
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_total_igual_a_soma_resulta_em_zero():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_total_um_acima_da_soma_resulta_em_um():
    assert fruit_distribution("5 apples and 6 oranges", 12) == 1


def test_r1_ordem_dos_numeros_nao_importa():
    assert fruit_distribution("6 oranges and 5 apples", 19) == 8


def test_r1_numeros_grandes():
    assert fruit_distribution("1000 apples and 2000 oranges", 10000) == 7000


def test_r1_multiplos_espacos_geram_tokens_vazios_ignorados():
    # split(' ') com espaços duplos gera '' que não é dígito
    assert fruit_distribution("5  apples  and  6  oranges", 19) == 8


def test_r1_numero_com_zeros_a_esquerda():
    # '007'.isdigit() é True e int('007') == 7
    assert fruit_distribution("007 apples and 1 oranges", 10) == 2


def test_r1_palavra_com_digitos_nao_e_contada():
    # 'a1' não é dígito, portanto não é somado
    assert fruit_distribution("a1 apples and 2 oranges", 10) == 8


def test_r1_numero_negativo_nao_e_contado():
    # '-3'.isdigit() é False: o sinal faz o token ser ignorado
    assert fruit_distribution("-3 apples and 2 oranges", 10) == 8


def test_r1_numero_decimal_nao_e_contado():
    # '2.5'.isdigit() é False: token ignorado
    assert fruit_distribution("2.5 apples and 2 oranges", 10) == 8


def test_r1_quebra_de_linha_junto_ao_numero_impede_contagem():
    # split(' ') não separa '\n'; '5\napples' não é dígito
    assert fruit_distribution("5\napples and 2 oranges", 10) == 8


def test_r1_tabulacao_junto_ao_numero_impede_contagem():
    assert fruit_distribution("5\tapples and 2 oranges", 10) == 8


def test_r1_numero_unicode_superscrito_e_contado_por_isdigit():
    # '²'.isdigit() é True, mas int('²') levanta ValueError
    with pytest.raises(ValueError):
        fruit_distribution("² apples and 2 oranges", 10)


def test_r1_n_negativo_resulta_em_valor_negativo():
    assert fruit_distribution("1 apples and 1 oranges", -5) == -7


def test_r1_n_float_retorna_float():
    # Não há validação de tipo: n float devolve float
    assert fruit_distribution("1 apples and 1 oranges", 10.5) == 8.5


def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("1 apples and 1 oranges", None)


def test_r1_s_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(123, 10)
