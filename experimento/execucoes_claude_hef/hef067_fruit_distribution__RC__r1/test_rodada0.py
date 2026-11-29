import pytest
from alvo import fruit_distribution


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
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
# R1 - Caminhos do código: laço, if i.isdigit() (verdadeiro e falso),
# list/sum, retorno n - sum(lis)
# ---------------------------------------------------------------------------

def test_r1_caminho_if_verdadeiro_extrai_apenas_digitos():
    # "apples", "and", "oranges" não são dígitos; apenas 5 e 6 entram na soma
    assert fruit_distribution("5 apples and 6 oranges", 50) == 39


def test_r1_caminho_if_falso_ignora_palavras_nao_numericas():
    assert fruit_distribution("apples and oranges", 10) == 10


def test_r1_caminho_if_falso_ignora_string_vazia_sem_digitos():
    # split(' ') sobre "" produz [""], que não é dígito
    assert fruit_distribution("", 7) == 7


def test_r1_caminho_laço_sem_elementos_soma_zero():
    assert fruit_distribution("", 0) == 0


def test_r1_caminho_laço_um_unico_numero():
    assert fruit_distribution("4", 10) == 6


def test_r1_caminho_laço_varios_numeros_sem_palavras():
    assert fruit_distribution("1 2 3 4", 20) == 10


def test_r1_caminho_laço_numeros_separados_por_palavras_variadas():
    assert fruit_distribution("1 red 2 green 3 blue", 10) == 4


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_limite_n_zero_com_frutas_resulta_negativo():
    assert fruit_distribution("1 apples and 2 oranges", 0) == -3


def test_r1_limite_n_igual_a_soma_resulta_zero_mangas():
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_limite_n_um_acima_da_soma_resulta_um_manga():
    assert fruit_distribution("5 apples and 6 oranges", 12) == 1


def test_r1_limite_n_um_abaixo_da_soma_resulta_menos_um():
    assert fruit_distribution("5 apples and 6 oranges", 10) == -1


def test_r1_limite_n_negativo():
    assert fruit_distribution("1 apples and 1 oranges", -5) == -7


# ---------------------------------------------------------------------------
# R1 - Valores-limite de contagem de frutas no texto
# ---------------------------------------------------------------------------

def test_r1_limite_zero_em_todas_as_frutas():
    assert fruit_distribution("0 apples and 0 oranges", 5) == 5


def test_r1_limite_numero_grande_em_texto():
    assert fruit_distribution("1000000 apples and 1 oranges", 1000005) == 4


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / comportamento atual com entradas não tratadas
# ---------------------------------------------------------------------------

def test_r1_entrada_invalida_numero_negativo_textual_e_ignorado():
    # "-3" não passa em isdigit(), então é ignorado
    assert fruit_distribution("-3 apples and 2 oranges", 10) == 8


def test_r1_entrada_invalida_decimal_e_ignorado():
    # "2.5" não passa em isdigit(), então é ignorado
    assert fruit_distribution("2.5 apples and 3 oranges", 10) == 7


def test_r1_entrada_invalida_numero_por_extenso_e_ignorado():
    assert fruit_distribution("five apples and 3 oranges", 10) == 7


def test_r1_entrada_invalida_espacos_multiplos_geram_tokens_vazios():
    # split(' ') com espaços duplos gera "" entre eles; não quebra e soma corretamente
    assert fruit_distribution("5  apples  and 6 oranges", 19) == 8


def test_r1_entrada_invalida_n_com_tipo_float_retorna_float():
    assert fruit_distribution("5 apples and 6 oranges", 19.5) == 8.5


def test_r1_entrada_invalida_string_com_tabulacao_nao_separa_numeros():
    # split(' ') não divide em tab; "5\t6" não é dígito e é ignorado
    assert fruit_distribution("5\t6", 10) == 10


def test_r1_entrada_invalida_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(None, 10)


def test_r1_entrada_invalida_n_none_levanta_type_error():
    with pytest.raises(TypeError):
        fruit_distribution("5 apples", None)


def test_r1_entrada_invalida_s_nao_string_levanta_attribute_error():
    with pytest.raises(AttributeError):
        fruit_distribution(123, 10)
