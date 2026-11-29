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


def test_r1_exemplo_docstring_positivo_impar_e_negativo_par():
    assert double_the_difference([9, -2]) == 81


def test_r1_exemplo_docstring_apenas_zero():
    assert double_the_difference([0]) == 0


def test_r1_lista_vazia_retorna_zero():
    assert double_the_difference([]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho do filtro "i > 0" (valores-limite ao redor de zero)
# ---------------------------------------------------------------------------

def test_r1_zero_e_ignorado_pois_nao_e_positivo():
    assert double_the_difference([0]) == 0


def test_r1_menos_um_e_ignorado_pois_negativo():
    assert double_the_difference([-1]) == 0


def test_r1_um_positivo_impar_e_considerado():
    # menor valor positivo, limite inferior do filtro "i > 0"
    assert double_the_difference([1]) == 1


def test_r1_negativo_impar_grande_e_ignorado():
    assert double_the_difference([-9]) == 0


def test_r1_negativos_impares_misturados_com_positivos_impares():
    assert double_the_difference([-3, 3]) == 9


# ---------------------------------------------------------------------------
# R1 - Caminho do filtro "i % 2 != 0" (paridade)
# ---------------------------------------------------------------------------

def test_r1_par_positivo_e_ignorado():
    assert double_the_difference([2]) == 0


def test_r1_impar_positivo_e_elevado_ao_quadrado():
    assert double_the_difference([3]) == 9


def test_r1_valores_pares_e_impares_em_sequencia():
    # 1 e 3 contam (1 + 9); 2 e 4 não contam
    assert double_the_difference([1, 2, 3, 4]) == 10


def test_r1_fronteira_par_impar_em_torno_de_dois():
    # 1 é ímpar (conta), 2 é par (não conta), 3 é ímpar (conta)
    assert double_the_difference([1, 2, 3]) == 10


def test_r1_impares_grandes_sao_elevados_ao_quadrado():
    assert double_the_difference([11, 13]) == 121 + 169


def test_r1_apenas_pares_positivos_retorna_zero():
    assert double_the_difference([2, 4, 6, 8]) == 0


def test_r1_apenas_impares_positivos_soma_quadrados():
    assert double_the_difference([1, 3, 5, 7]) == 1 + 9 + 25 + 49


# ---------------------------------------------------------------------------
# R1 - Caminho do filtro "'.' not in str(i)" (valores não inteiros)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_positivo_impar_e_ignorado_por_conter_ponto():
    # 3.0 é ímpar e positivo, mas a representação contém "." -> ignorado
    assert double_the_difference([3.0]) == 0


def test_r1_float_fracionario_e_ignorado():
    assert double_the_difference([1.5]) == 0


def test_r1_float_fracionario_pequeno_e_ignorado():
    assert double_the_difference([0.5]) == 0


def test_r1_float_misturado_com_inteiros_impares():
    # somente o inteiro 3 é considerado; 3.0 e 1.5 são ignorados
    assert double_the_difference([3, 3.0, 1.5]) == 9


def test_r1_float_negativo_e_ignorado():
    assert double_the_difference([-3.0]) == 0


def test_r1_float_par_e_ignorado():
    assert double_the_difference([2.0]) == 0


# ---------------------------------------------------------------------------
# R1 - Combinação dos três filtros em uma mesma lista
# ---------------------------------------------------------------------------

def test_r1_lista_mista_com_todos_os_tipos_de_entrada():
    # 1 -> 1 (conta); -3 ignorado (negativo); 2 ignorado (par);
    # 5.0 ignorado (float); 7 -> 49 (conta); 0 ignorado
    assert double_the_difference([1, -3, 2, 5.0, 7, 0]) == 1 + 49


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert double_the_difference([3, 1, 2]) == double_the_difference([1, 2, 3]) == 10


def test_r1_elementos_repetidos_sao_somados_novamente():
    assert double_the_difference([3, 3, 3]) == 27


# ---------------------------------------------------------------------------
# R1 - Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro_para_entrada_inteira():
    resultado = double_the_difference([1, 3])
    assert isinstance(resultado, int)
    assert resultado == 10


def test_r1_retorno_vazio_e_inteiro_zero():
    resultado = double_the_difference([])
    assert isinstance(resultado, int)
    assert resultado == 0
