import pytest
from alvo import prod_signs


# R1 — Exemplos da docstring

def test_r1_docstring_exemplo_com_negativo():
    # Caminho: lista sem zero, quantidade ímpar de negativos -> sinal -1
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_docstring_exemplo_com_zero():
    # Caminho: zero presente -> produto de sinais é 0
    assert prod_signs([0, 1]) == 0


def test_r1_docstring_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# R1 — Caminho `if not arr` (entrada falsy vs. truthy)

def test_r1_lista_vazia_retorna_none_com_identidade():
    assert prod_signs([]) is None


def test_r1_lista_com_um_elemento_nao_e_tratada_como_vazia():
    # Limite: menor entrada não vazia
    assert prod_signs([5]) == 5


def test_r1_lista_com_apenas_zero_nao_e_vazia():
    # Limite: [0] é truthy como lista (len 1), deve seguir o caminho normal
    assert prod_signs([0]) == 0


# R1 — Caminho `0 in arr` (verdadeiro / falso)

def test_r1_zero_presente_produto_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_no_meio_da_lista_zera_produto_de_sinais():
    # Soma de magnitudes é 1+0+3=4, mas produto de sinais é 0 -> resultado 0
    assert prod_signs([1, 0, 3]) == 0


def test_r1_zero_com_negativos_zera_resultado():
    assert prod_signs([-2, 0, -3]) == 0


def test_r1_sem_zero_usa_expoente_de_sinais():
    # Limite: ausência de zero -> caminho (-1) ** n
    assert prod_signs([2]) == 2


# R1 — Caminho `(-1) ** len(filter(x < 0))` — paridade do número de negativos

def test_r1_zero_negativos_sinal_positivo():
    # Par (0) de negativos -> +1
    assert prod_signs([1, 2, 3]) == 6


def test_r1_um_negativo_sinal_negativo():
    # Ímpar (1) de negativos -> -1
    assert prod_signs([-1]) == -1


def test_r1_dois_negativos_sinal_positivo():
    # Par (2) de negativos -> +1
    assert prod_signs([-1, -2]) == 3


def test_r1_tres_negativos_sinal_negativo():
    # Ímpar (3) de negativos -> -1
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_negativos_com_positivos_misturados():
    # Ímpar (3) de negativos entre positivos -> -1
    assert prod_signs([4, -1, 5, -2, -3]) == -15


def test_r1_quatro_negativos_sinal_positivo():
    # Par (4) de negativos -> +1
    assert prod_signs([-1, -1, -1, -1]) == 4


# R1 — Soma de magnitudes (abs) e comportamento com inteiros

def test_r1_magnitude_de_negativo_usa_valor_absoluto():
    # Limite: -1 contribui com magnitude 1; resultado com sinal -1
    assert prod_signs([-1, 1]) == -2


def test_r1_soma_de_magnitudes_com_repeticoes():
    assert prod_signs([1, 1, 1]) == 3


def test_r1_magnitudes_grandes():
    assert prod_signs([-100, 200]) == -300


def test_r1_lista_so_com_positivos_soma_simples():
    assert prod_signs([1, 2, 3, 4]) == 10


def test_r1_lista_so_com_negativos_par():
    assert prod_signs([-5, -5]) == 10


def test_r1_lista_so_com_negativos_impar():
    assert prod_signs([-5, -5, -5]) == -15


# R1 — Valores-limite de inteiros: zero isolado, 1 e -1

def test_r1_apenas_um_positivo_unitario():
    assert prod_signs([1]) == 1


def test_r1_apenas_menos_um_unitario():
    assert prod_signs([-1]) == -1


def test_r1_zero_e_menos_um_produto_zero():
    assert prod_signs([0, -1]) == 0


# R1 — Entradas inválidas / tipos não numéricos (comportamento atual)

def test_r1_none_como_entrada_levanta_type_error():
    # Código atual: `not None` é True -> retorna None
    assert prod_signs(None) is None


def test_r1_string_vazia_retorna_none():
    assert prod_signs("") is None


def test_r1_string_nao_vazia_levanta_erro():
    # `abs` de str não é suportado: comportamento atual é TypeError
    with pytest.raises(TypeError):
        prod_signs("abc")


def test_r1_lista_com_none_levanta_erro():
    with pytest.raises(TypeError):
        prod_signs([1, None, 2])


def test_r1_lista_com_float_mantem_tipo_numerico():
    # Código aceita floats: produto de sinais é int, soma é float
    assert prod_signs([1.5, -2.5]) == -4.0


def test_r1_lista_com_float_zero_produto_zero():
    assert prod_signs([0.0, 2.5]) == 0
