import pytest
from alvo import fruit_distribution


# R1 — Exemplos da docstring

def test_r1_exemplo_5_maçãs_6_laranjas_total_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_maçãs_1_laranja_total_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_maçãs_3_laranjas_total_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_maçãs_1_laranja_total_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


# R1 — Caminho do laço: tokens não numéricos são ignorados (if i.isdigit() falso)

def test_r1_ignora_tokens_nao_numericos_e_soma_apenas_digitos():
    assert fruit_distribution("apples and oranges 4 5", 20) == 11


def test_r1_string_sem_numeros_retorna_n():
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_string_vazia_retorna_n():
    # "".split(' ') -> [''], ''.isdigit() é False
    assert fruit_distribution("", 7) == 7


# R1 — Caminho do if: token composto só de dígitos é convertido e somado

def test_r1_um_unico_numero_na_string_e_subtraido():
    assert fruit_distribution("9", 15) == 6


def test_r1_numeros_com_varios_digitos_sao_somados_corretamente():
    assert fruit_distribution("123 apples and 456 oranges", 1000) == 421


def test_r1_zero_como_token_numerico_e_subtraido_como_zero():
    assert fruit_distribution("0 apples and 0 oranges", 5) == 5


# R1 — Valores-limite de n

def test_r1_n_zero_com_frutas_zero_retorna_zero():
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_n_igual_a_soma_retorna_zero_manga():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_n_menor_que_soma_retorna_negativo():
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_n_negativo_retorna_valor_negativo():
    assert fruit_distribution("1 apples and 2 oranges", -10) == -13


# R1 — Entradas com espaços extras (split(' ') gera tokens vazios, ignorados)

def test_r1_espacos_duplos_entre_tokens_sao_ignorados():
    assert fruit_distribution("5  apples  and 6 oranges", 19) == 8


def test_r1_espaco_no_inicio_e_fim_e_ignorado():
    assert fruit_distribution(" 5 apples and 6 oranges ", 19) == 8


# R1 — Entradas inválidas / tratamento de tipo

def test_r1_numero_com_sinal_negativo_nao_e_somado():
    # "-5".isdigit() é False: o token é ignorado
    assert fruit_distribution("-5 apples and 6 oranges", 19) == 13


def test_r1_numero_decimal_nao_e_somado():
    # "2.5".isdigit() é False: o token é ignorado
    assert fruit_distribution("2.5 apples and 6 oranges", 19) == 13


def test_r1_n_float_retorna_float():
    assert fruit_distribution("5 apples and 6 oranges", 19.5) == 8.5


def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples and 6 oranges", None)


def test_r1_s_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(123, 10)


@pytest.mark.parametrize("s, n, esperado", [
    ("1 2 3", 10, 4),
    ("10 20 30", 100, 40),
    ("1 a 2 b 3", 10, 4),
])
def test_r1_parametrizado_somatorio_de_todos_os_digitos(s, n, esperado):
    assert fruit_distribution(s, n) == esperado
