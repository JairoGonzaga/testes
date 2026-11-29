import pytest
from alvo import double_the_difference


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_mistura_impares_e_pares():
    # 1 -> 1, 3 -> 9, 2 e 0 ignorados (pares)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_exemplo_docstring_apenas_negativos_e_zero():
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_exemplo_docstring_impar_positivo_e_negativo():
    # 9 -> 81, -2 ignorado (negativo e par)
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_docstring_apenas_zero():
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 - Condicao i > 0 (valores-limite ao redor de zero)
# ---------------------------------------------------------------------------

def test_r1_positivo_menos_um_e_ignorado():
    # -1 e impar mas negativo: ignorado
    assert double_the_difference([-1]) == 0


def test_r1_zero_e_ignorado_por_nao_ser_positivo():
    assert double_the_difference([0]) == 0


def test_r1_um_e_o_menor_positivo_impar_aceito():
    assert double_the_difference([1]) == 1


def test_r1_negativo_impar_grande_ignorado():
    assert double_the_difference([-9]) == 0


# ---------------------------------------------------------------------------
# R1 - Condicao i % 2 != 0 (impar vs par, valores-limite)
# ---------------------------------------------------------------------------

def test_r1_par_positivo_dois_ignorado():
    assert double_the_difference([2]) == 0


def test_r1_impar_tres_aceito():
    assert double_the_difference([3]) == 9


def test_r1_par_grande_ignorado():
    assert double_the_difference([100]) == 0


def test_r1_impar_grande_aceito():
    assert double_the_difference([101]) == 101 ** 2


# ---------------------------------------------------------------------------
# R1 - Condicao "." not in str(i) (inteiros vs floats)
# ---------------------------------------------------------------------------

def test_r1_float_impar_visualmente_e_ignorado():
    # 3.0 e impar em valor, mas str(3.0) contem "." -> ignorado
    assert double_the_difference([3.0]) == 0


def test_r1_float_nao_inteiro_ignorado():
    assert double_the_difference([1.5]) == 0


def test_r1_float_impar_com_parte_fracionaria_ignorado():
    assert double_the_difference([9.7]) == 0


def test_r1_mistura_float_e_inteiro_so_inteiro_conta():
    # 3.0 ignorado (float), 3 contado -> 9
    assert double_the_difference([3.0, 3]) == 9


def test_r1_float_positivo_grande_ignorado():
    assert double_the_difference([1e3]) == 0


def test_r1_notacao_cientifica_negativa_ignorada():
    assert double_the_difference([-1e3]) == 0


# ---------------------------------------------------------------------------
# R1 - Combinacoes das tres condicoes (caminhos do and)
# ---------------------------------------------------------------------------

def test_r1_todas_condicoes_verdadeiras_somam_quadrado():
    assert double_the_difference([5]) == 25


def test_r1_negativo_e_impar_falha_so_na_primeira_condicao():
    assert double_the_difference([-5]) == 0


def test_r1_positivo_e_par_falha_so_na_segunda_condicao():
    assert double_the_difference([4]) == 0


def test_r1_positivo_impar_float_falha_so_na_terceira_condicao():
    assert double_the_difference([5.0]) == 0


def test_r1_negativo_par_falha_em_duas_condicoes():
    assert double_the_difference([-4]) == 0


# ---------------------------------------------------------------------------
# R1 - Soma de quadrados (acumulacao)
# ---------------------------------------------------------------------------

def test_r1_soma_varios_impares_positivos():
    # 1 + 9 + 25 = 35 quadrados
    assert double_the_difference([1, 3, 5]) == 1 + 9 + 25


def test_r1_soma_ignora_pares_no_meio_da_lista():
    assert double_the_difference([1, 2, 3, 4, 5]) == 1 + 9 + 25


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([5, 1, 3]) == double_the_difference([1, 3, 5])


def test_r1_elementos_repetidos_sao_somados():
    assert double_the_difference([3, 3, 3]) == 27


def test_r1_lista_so_com_invalidos_retorna_zero():
    assert double_the_difference([-1, 0, 2, 4.0, -3.5]) == 0


def test_r1_lista_mista_valida_e_invalida():
    # validos: 1 (1), 7 (49); invalidos: -3, 2, 4.0, 0, -9.0
    assert double_the_difference([1, -3, 2, 4.0, 7, 0, -9.0]) == 1 + 49


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada (comportamento atual preservado)
# ---------------------------------------------------------------------------

def test_r1_bool_true_e_tratado_como_inteiro_impar():
    # True > 0, True % 2 == 1, str(True) nao contem "." -> True**2 == 1
    assert double_the_difference([True]) == 1


def test_r1_bool_false_e_ignorado():
    assert double_the_difference([False]) == 0


def test_r1_string_numerica_gera_erro_de_comparacao():
    # "3" > 0 levanta TypeError em Python 3
    with pytest.raises(TypeError):
        double_the_difference(["3"])


def test_r1_none_na_lista_gera_erro():
    with pytest.raises(TypeError):
        double_the_difference([None])


def test_r1_tuple_de_entrada_funciona_como_lista():
    assert double_the_difference((1, 3, 2)) == 10


def test_r1_entrada_nao_iteravel_gera_erro():
    with pytest.raises(TypeError):
        double_the_difference(5)


def test_r1_grande_inteiro_impar_positivo():
    assert double_the_difference([10**6 + 1]) == (10**6 + 1) ** 2
