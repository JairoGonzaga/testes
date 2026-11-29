import pytest
from alvo import double_the_difference


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_mista_pares_e_impares():
    # 1 + 9 + 0 + 0 = 10
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_exemplo_docstring_somente_negativos_e_zero():
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_exemplo_docstring_impar_positivo_com_par_negativo():
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_docstring_somente_zero():
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho da condição `i > 0` (valores-limite em torno de zero)
# ---------------------------------------------------------------------------

def test_r1_zero_e_ignorado_pois_nao_e_maior_que_zero():
    assert double_the_difference([0]) == 0


def test_r1_um_positivo_e_incluido_no_limite_inferior():
    # menor inteiro positivo ímpar: 1 -> 1**2 = 1
    assert double_the_difference([1]) == 1


def test_r1_menos_um_e_ignorado_no_limite_negativo():
    assert double_the_difference([-1]) == 0


def test_r1_negativo_impar_grande_e_ignorado():
    assert double_the_difference([-3, -5, -101]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho da condição `i % 2 != 0` (ímpar x par)
# ---------------------------------------------------------------------------

def test_r1_par_positivo_e_ignorado():
    assert double_the_difference([2]) == 0


def test_r1_impar_positivo_e_incluido():
    assert double_the_difference([3]) == 9


def test_r1_varios_pares_positivos_resultam_em_zero():
    assert double_the_difference([2, 4, 6, 8, 100]) == 0


def test_r1_varios_impares_positivos_somam_quadrados():
    # 1 + 9 + 25 + 49 = 84
    assert double_the_difference([1, 3, 5, 7]) == 84


def test_r1_impar_grande_positivo():
    assert double_the_difference([99]) == 99 ** 2


# ---------------------------------------------------------------------------
# R1 - Caminho da condição `"." not in str(i)` (não-inteiros)
# ---------------------------------------------------------------------------

def test_r1_float_impar_positivo_e_ignorado():
    # 3.0 é ímpar em valor, mas contém "." na representação -> ignorado
    assert double_the_difference([3.0]) == 0


def test_r1_float_fracionario_e_ignorado():
    assert double_the_difference([1.5]) == 0


def test_r1_float_misto_so_inteiros_impares_contam():
    # apenas 1 e 5 passam; 3.0, 2.5 e 7.0 são ignorados
    assert double_the_difference([1, 3.0, 2.5, 5, 7.0]) == 1 + 25


def test_r1_float_negativo_ignorado():
    assert double_the_difference([-3.0]) == 0


def test_r1_float_representacao_cientifica_contem_ponto_e_e_ignorado():
    # str(1e2) == '100.0' -> contém "."
    assert double_the_difference([1e2]) == 0


def test_r1_float_muito_pequeno_contem_ponto_e_e_ignorado():
    # str(1e-05) == '1e-05' não contém ".", mas ainda é positivo e não é
    # divisível por 2 como inteiro; i % 2 != 0 é True. Como não contém ".",
    # é incluído: (1e-05)**2 é a soma esperada.
    assert double_the_difference([1e-05]) == pytest.approx((1e-05) ** 2)


# ---------------------------------------------------------------------------
# R1 - Combinações de condições e entradas heterogêneas
# ---------------------------------------------------------------------------

def test_r1_todas_as_condicoes_falsas_ao_mesmo_tempo():
    # negativo, par e float: nenhum elemento contribui
    assert double_the_difference([-2, -4.0, 0, 2, 4.0]) == 0


def test_r1_mistura_de_todos_os_filtros():
    # 1 (ok), -1 (neg), 2 (par), 3.0 (float), 5 (ok), 0 (zero), -7 (neg)
    assert double_the_difference([1, -1, 2, 3.0, 5, 0, -7]) == 1 + 25


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([7, 1, 5]) == double_the_difference([1, 5, 7]) == 75


def test_r1_elementos_repetidos_sao_somados_individualmente():
    assert double_the_difference([3, 3, 3]) == 27


def test_r1_lista_so_com_pares_e_negativos_resulta_zero():
    assert double_the_difference([2, -2, 4, -4, 0]) == 0


def test_r1_resultado_usa_quadrado_do_inteiro_impar():
    assert double_the_difference([11]) == 121
