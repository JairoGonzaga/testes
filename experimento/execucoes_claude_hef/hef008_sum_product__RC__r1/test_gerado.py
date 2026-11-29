import pytest
from alvo import sum_product


# R1 - Lista vazia: soma = 0 e produto = 1 (elementos neutros)
def test_r1_lista_vazia_retorna_soma_zero_e_produto_um():
    assert sum_product([]) == (0, 1)


# R1 - Exemplo da docstring
def test_r1_exemplo_docstring_1_2_3_4():
    assert sum_product([1, 2, 3, 4]) == (10, 24)


# R1 - Retorno é uma tupla (soma, produto) na ordem correta
def test_r1_retorno_e_tupla_soma_depois_produto():
    resultado = sum_product([2, 3])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert resultado == (5, 6)


# R1 - Laço: um único elemento
def test_r1_um_elemento_positivo():
    assert sum_product([5]) == (5, 5)


def test_r1_um_elemento_negativo():
    assert sum_product([-5]) == (-5, -5)


def test_r1_um_elemento_zero():
    assert sum_product([0]) == (0, 0)


# R1 - Laço: múltiplos elementos com diferentes sinais
def test_r1_dois_elementos_positivos():
    assert sum_product([2, 3]) == (5, 6)


def test_r1_inteiros_negativos_soma_e_produto():
    # soma = -6, produto = (-1)*(-2)*(-3) = -6
    assert sum_product([-1, -2, -3]) == (-6, -6)


def test_r1_mistura_positivos_e_negativos():
    # soma = 1 + (-2) + 3 = 2, produto = 1 * -2 * 3 = -6
    assert sum_product([1, -2, 3]) == (2, -6)


def test_r1_par_positivo_negativo_produto_negativo():
    assert sum_product([4, -4]) == (0, -16)


# R1 - Valores-limite com zero: produto zera, soma não
def test_r1_zero_no_inicio_zera_produto():
    assert sum_product([0, 1, 2, 3]) == (6, 0)


def test_r1_zero_no_fim_zera_produto():
    assert sum_product([1, 2, 3, 0]) == (6, 0)


def test_r1_zero_no_meio_zera_produto():
    assert sum_product([3, 0, 7]) == (10, 0)


def test_r1_todos_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


# R1 - Valores-limite com 1 (elemento neutro do produto)
def test_r1_uns_nao_alteram_produto():
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_um_com_outro_numero_preserva_produto():
    assert sum_product([1, 7]) == (8, 7)


def test_r1_menos_um_inverte_sinal_do_produto():
    assert sum_product([-1, 5]) == (4, -5)


def test_r1_menos_um_duas_vezes_mantem_sinal():
    assert sum_product([-1, -1, 5]) == (3, 5)


# R1 - Soma e produto se cancelam
def test_r1_soma_zero_com_produto_nao_zero():
    assert sum_product([5, -5, 1]) == (1, -25)


# R1 - Inteiros grandes (sem overflow em Python)
def test_r1_inteiros_grandes_nao_estouram():
    grande = 10**18
    assert sum_product([grande, grande]) == (2 * grande, grande * grande)


def test_r1_produto_de_muitos_elementos():
    assert sum_product([2, 2, 2, 2, 2, 2, 2, 2, 2, 2]) == (20, 1024)


# R1 - Ordem não altera soma nem produto (comutatividade)
def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert sum_product([4, 1, 3, 2]) == sum_product([1, 2, 3, 4]) == (10, 24)


# R1 - Entradas inválidas: o código não valida tipos, então o comportamento atual é propagar o erro do Python
def test_r1_none_lanca_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_elemento_nao_numerico_lanca_type_error():
    with pytest.raises(TypeError):
        sum_product([1, "2", 3])


def test_r1_float_no_lugar_de_int_retorna_float():
    # Comportamento atual: o código aceita floats sem conversão
    assert sum_product([1.5, 2]) == (3.5, 3.0)
