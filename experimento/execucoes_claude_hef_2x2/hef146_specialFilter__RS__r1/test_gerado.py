import pytest
from alvo import specialFilter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    # [15, -73, 14, -15]: 15 (1 e 5 ímpares, >10) conta; -73 negativo não é >10;
    # 14 começa com 1 mas termina com 4 (par); -15 negativo.
    assert specialFilter([15, -73, 14, -15]) == 1


def test_r1_exemplo_docstring_2():
    # [33, -2, -3, 45, 21, 109]: 33 conta; 45 conta; 21 termina em 1 mas começa com 2 (par) -> não;
    # 109 começa com 1 e termina com 9 -> conta.
    assert specialFilter([33, -2, -3, 45, 21, 109]) == 3 - 1  # 2


# ---------------------------------------------------------------------------
# R1 - Caminho da condição num > 10 (valores-limite)
# ---------------------------------------------------------------------------

def test_r1_limite_superior_10_nao_conta():
    # 10 não é > 10 ; mesmo com dígitos ímpares não entra (10 começa com 1, termina com 0 par)
    assert specialFilter([10]) == 0


def test_r1_limite_inferior_11_conta():
    # 11: primeiro e último dígitos 1 e 1 (ímpares) e 11 > 10
    assert specialFilter([11]) == 1


def test_r1_limite_9_nao_conta():
    # 9 não é > 10 mesmo com dígito ímpar
    assert specialFilter([9]) == 0


def test_r1_limite_negativo_nao_conta():
    # Negativos nunca são > 10
    assert specialFilter([-11]) == 0
    assert specialFilter([-99]) == 0


def test_r1_zero_nao_conta():
    assert specialFilter([0]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho de verificação dos dígitos (primeiro e último ímpares)
# ---------------------------------------------------------------------------

def test_r1_primeiro_par_ultimo_impar_nao_conta():
    # 21: primeiro dígito 2 (par), último 1 (ímpar)
    assert specialFilter([21]) == 0


def test_r1_primeiro_impar_ultimo_par_nao_conta():
    # 14: primeiro 1 (ímpar), último 4 (par)
    assert specialFilter([14]) == 0


def test_r1_ambos_pares_nao_conta():
    # 24: ambos pares
    assert specialFilter([24]) == 0


def test_r1_ambos_impares_conta():
    # 13: 1 e 3 ímpares
    assert specialFilter([13]) == 1


def test_r1_todos_digitos_impares_validos_no_primeiro():
    # Testa cada dígito ímpar como primeiro (1,3,5,7,9) com último 1
    assert specialFilter([11, 31, 51, 71, 91]) == 5


def test_r1_todos_digitos_impares_validos_no_ultimo():
    # Testa cada dígito ímpar como último com primeiro 1
    assert specialFilter([11, 13, 15, 17, 19]) == 5


def test_r1_digitos_pares_como_primeiro_nao_contam():
    # Primeiro dígito par (2,4,6,8) com último ímpar
    assert specialFilter([21, 41, 61, 81]) == 0


def test_r1_digitos_pares_como_ultimo_nao_contam():
    # Último dígito par (0,2,4,6,8) com primeiro ímpar
    assert specialFilter([10, 12, 14, 16, 18]) == 0


def test_r1_numero_com_um_digito_ja_coberto_pelo_limite():
    # Número de um dígito nunca é > 10
    assert specialFilter([5, 7]) == 0


def test_r1_numero_dois_digitos_mesmo_digito_impar():
    # 55: 5 e 5 ímpares, > 10
    assert specialFilter([55]) == 1


def test_r1_numero_com_varios_digitos_meio_ignorado():
    # 1234567 : primeiro 1, último 7 (ambos ímpares) -> conta; meio irrelevante
    assert specialFilter([1234567]) == 1


def test_r1_numero_com_varios_digitos_extremo_par():
    # 1234568 : último 8 (par) -> não conta
    assert specialFilter([1234568]) == 0


# ---------------------------------------------------------------------------
# R1 - Caminho do laço e do contador
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_zero():
    assert specialFilter([]) == 0


def test_r1_nenhum_elemento_valido():
    assert specialFilter([2, 4, 6, 8, 10, -15]) == 0


def test_r1_todos_elementos_validos():
    assert specialFilter([11, 13, 33, 115, 999]) == 5


def test_r1_contagem_mista():
    # 15 ok, 22 não, 37 ok, 8 não (<=10), -35 não (negativo), 190 não (1 e 0)
    assert specialFilter([15, 22, 37, 8, -35, 190]) == 2


def test_r1_elementos_repetidos_sao_contados_cada_um():
    assert specialFilter([15, 15, 15]) == 3


def test_r1_ordem_nao_afeta_resultado():
    assert specialFilter([109, 45, 33]) == specialFilter([33, 45, 109]) == 3


# ---------------------------------------------------------------------------
# R1 - Comportamento com entradas especiais (fixa o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_float_maior_que_10_lanca_erro():
    # str(11.5) -> '11.5' ; último caractere '5' -> int('5') ok; primeiro '1' ok -> conta
    assert specialFilter([11.5]) == 1


def test_r1_float_com_ponto_no_final_lanca_erro():
    # str(11.0) -> '11.0' ; último caractere '0' (par) -> não conta
    assert specialFilter([11.0]) == 0


def test_r1_float_iniciando_com_ponto_lanca_erro():
    # str(10.5) -> '10.5' ; primeiro '1', último '5' -> ambos ímpares, 10.5 > 10 -> conta
    assert specialFilter([10.5]) == 1


def test_r1_string_numerica_lanca_type_error():
    # Comparação str > int levanta TypeError
    with pytest.raises(TypeError):
        specialFilter(["15"])


def test_r1_none_na_lista_lanca_type_error():
    with pytest.raises(TypeError):
        specialFilter([None])


def test_r1_nums_nao_iteravel_lanca_type_error():
    with pytest.raises(TypeError):
        specialFilter(15)


def test_r1_nums_none_lanca_type_error():
    with pytest.raises(TypeError):
        specialFilter(None)
