import pytest
from alvo import double_the_difference


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_mistura_pares_e_impares():
    # 1 -> 1, 3 -> 9, 2 e 0 ignorados (pares)
    assert double_the_difference([1, 3, 2, 0]) == 10


def test_r1_exemplo_docstring_apenas_negativos_e_zero():
    assert double_the_difference([-1, -2, 0]) == 0


def test_r1_exemplo_docstring_impar_positivo_com_negativo_par():
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_docstring_apenas_zero():
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 - Filtro "i > 0": valores-limite e negativos
# ---------------------------------------------------------------------------

def test_r1_zero_e_ignorado_mesmo_sendo_multiplo_de_outros():
    assert double_the_difference([0, 0, 0]) == 0


def test_r1_menos_um_e_ignorado():
    # -1 é ímpar, mas negativo: deve ser ignorado
    assert double_the_difference([-1]) == 0


def test_r1_um_positivo_e_considerado():
    # limite inferior do filtro i > 0
    assert double_the_difference([1]) == 1


def test_r1_negativo_impar_ignorado_com_positivo_impar_presente():
    assert double_the_difference([-3, 3]) == 9


def test_r1_negativos_pares_e_impares_todos_ignorados():
    assert double_the_difference([-10, -9, -4, -3, -2, -1]) == 0


# ---------------------------------------------------------------------------
# R1 - Filtro "i % 2 != 0": ímpares versus pares
# ---------------------------------------------------------------------------

def test_r1_pares_positivos_sao_ignorados():
    assert double_the_difference([2, 4, 6, 8, 100]) == 0


def test_r1_dois_e_ignorado_tres_e_considerado():
    # limite par/ímpar
    assert double_the_difference([2, 3]) == 9


def test_r1_impar_grande_eleva_ao_quadrado():
    assert double_the_difference([99]) == 99 ** 2


def test_r1_soma_de_varios_impares_positivos():
    assert double_the_difference([1, 3, 5, 7]) == 1 + 9 + 25 + 49


# ---------------------------------------------------------------------------
# R1 - Filtro "'.' not in str(i)": floats são ignorados
# ---------------------------------------------------------------------------

def test_r1_float_impar_com_parte_decimal_zero_e_ignorado():
    # 3.0 é ímpar e positivo, mas a representação contém "."
    assert double_the_difference([3.0]) == 0


def test_r1_float_nao_inteiro_e_ignorado():
    assert double_the_difference([1.5, 2.5, 3.7]) == 0


def test_r1_float_misturado_com_inteiros_impares():
    # somente o inteiro 3 conta; 1.0 e 5.5 são ignorados
    assert double_the_difference([1.0, 3, 5.5]) == 9


def test_r1_float_negativo_ignorado():
    assert double_the_difference([-3.0]) == 0


def test_r1_float_pequeno_positivo_ignorado():
    assert double_the_difference([0.5]) == 0


# ---------------------------------------------------------------------------
# R1 - Cálculo de soma de quadrados
# ---------------------------------------------------------------------------

def test_r1_quadrado_de_um_e_um():
    assert double_the_difference([1]) == 1


def test_r1_soma_de_quadrados_de_impares_mistos():
    # 1, 3, 5 positivos; -5 ignorado; 4 par ignorado
    assert double_the_difference([1, 3, 5, -5, 4]) == 1 + 9 + 25


def test_r1_lista_com_repeticoes_soma_todas_as_ocorrencias():
    assert double_the_difference([3, 3, 3]) == 27


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([7, 1, 5]) == double_the_difference([1, 5, 7])


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / tipos não numéricos
# ---------------------------------------------------------------------------

def test_r1_string_numerica_ignorada_por_comparacao_com_zero_falha():
    # Comportamento atual: strings disparam TypeError na comparação i > 0
    with pytest.raises(TypeError):
        double_the_difference(["3"])


def test_r1_none_na_lista_dispara_type_error():
    with pytest.raises(TypeError):
        double_the_difference([None])


def test_r1_lista_com_none_e_impar_positivo_dispara_type_error():
    with pytest.raises(TypeError):
        double_the_difference([3, None])


def test_r1_booleano_true_tratado_como_inteiro_um():
    # True > 0 é True, True % 2 == 1, "." não está em "True": conta como 1
    assert double_the_difference([True]) == 1


def test_r1_booleano_false_ignorado():
    assert double_the_difference([False]) == 0


# ---------------------------------------------------------------------------
# R1 - Combinações e casos de borda gerais
# ---------------------------------------------------------------------------

def test_r1_lista_com_todos_os_tipos_de_filtro_combinados():
    # 1 (ok), -3 (neg), 4 (par), 5.0 (float), 7 (ok), 0 (zero)
    assert double_the_difference([1, -3, 4, 5.0, 7, 0]) == 1 + 49


def test_r1_resultado_e_inteiro():
    assert isinstance(double_the_difference([1, 3]), int)


def test_r1_lista_grande_de_impares_positivos():
    lst = list(range(1, 1001, 2))  # 1, 3, ..., 999
    esperado = sum(i ** 2 for i in lst)
    assert double_the_difference(lst) == esperado


def test_r1_lista_grande_de_pares_retorna_zero():
    assert double_the_difference(list(range(0, 1000, 2))) == 0
