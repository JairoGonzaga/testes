import pytest

from alvo import below_threshold


# R1 — Retorna True se todos os números da lista forem menores que t.

def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: todos os elementos abaixo de 100
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: 20 >= 5
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_lista_vazia_retorna_true():
    # Laço não executa; cai no retorno True
    assert below_threshold([], 10) is True


def test_r1_lista_vazia_com_threshold_negativo_retorna_true():
    assert below_threshold([], -1) is True


def test_r1_lista_com_um_elemento_abaixo_retorna_true():
    assert below_threshold([3], 4) is True


def test_r1_lista_com_um_elemento_igual_retorna_false():
    # Limite: e == t deve falhar (comparação é >=)
    assert below_threshold([4], 4) is False


def test_r1_lista_com_um_elemento_acima_retorna_false():
    assert below_threshold([5], 4) is False


# Valores-limite do operador >= (e >= t)

def test_r1_limite_um_abaixo_do_threshold_retorna_true():
    assert below_threshold([9], 10) is True


def test_r1_limite_igual_ao_threshold_retorna_false():
    assert below_threshold([10], 10) is False


def test_r1_limite_um_acima_do_threshold_retorna_false():
    assert below_threshold([11], 10) is False


def test_r1_elemento_igual_ao_threshold_no_meio_da_lista_retorna_false():
    assert below_threshold([1, 5, 10, 3], 10) is False


def test_r1_elemento_igual_ao_threshold_no_inicio_retorna_false():
    assert below_threshold([10, 1, 2], 10) is False


def test_r1_elemento_igual_ao_threshold_no_fim_retorna_false():
    assert below_threshold([1, 2, 10], 10) is False


def test_r1_primeiro_elemento_viola_interrompe_e_retorna_false():
    # Retorno antecipado: elementos seguintes não alteram o resultado
    assert below_threshold([100, 1, 2, 3], 10) is False


def test_r1_multiplos_elementos_violando_retorna_false():
    assert below_threshold([20, 30, 40], 10) is False


def test_r1_todos_elementos_abaixo_retorna_true():
    assert below_threshold([0, 1, 2, 3, 4, 5], 6) is True


# Valores negativos e zero

def test_r1_numeros_negativos_abaixo_do_threshold_retorna_true():
    assert below_threshold([-5, -10, -1], 0) is True


def test_r1_zero_com_threshold_zero_retorna_false():
    # 0 >= 0
    assert below_threshold([0], 0) is False


def test_r1_zero_com_threshold_positivo_retorna_true():
    assert below_threshold([0], 1) is True


def test_r1_negativo_acima_de_threshold_negativo_retorna_false():
    # -2 >= -3
    assert below_threshold([-2], -3) is False


def test_r1_threshold_negativo_com_elemento_abaixo_retorna_true():
    assert below_threshold([-10, -20], -5) is True


def test_r1_threshold_negativo_com_elemento_igual_retorna_false():
    assert below_threshold([-5], -5) is False


# Lista com elementos repetidos

def test_r1_elementos_repetidos_abaixo_retorna_true():
    assert below_threshold([2, 2, 2, 2], 3) is True


def test_r1_elementos_repetidos_iguais_ao_threshold_retorna_false():
    assert below_threshold([3, 3, 3], 3) is False


# Tipos de valor de retorno (fixa o comportamento atual)

def test_r1_retorno_e_booleano_true():
    resultado = below_threshold([1], 2)
    assert isinstance(resultado, bool)
    assert resultado is True


def test_r1_retorno_e_booleano_false():
    resultado = below_threshold([3], 2)
    assert isinstance(resultado, bool)
    assert resultado is False


# Entradas com tipos não numéricos: o código usa >= diretamente,
# então o comportamento depende do suporte do Python à comparação.

def test_r1_floats_abaixo_do_threshold_retorna_true():
    assert below_threshold([1.5, 2.5], 3) is True


def test_r1_float_igual_ao_threshold_retorna_false():
    assert below_threshold([3.0], 3) is False


def test_r1_float_acima_do_threshold_retorna_false():
    assert below_threshold([3.1], 3) is False


def test_r1_threshold_float_com_elementos_inteiros():
    assert below_threshold([1, 2], 2.5) is True
    assert below_threshold([1, 3], 2.5) is False


def test_r1_tupla_como_entrada_funciona_por_iteracao():
    # Código itera sobre qualquer iterável; fixa esse comportamento
    assert below_threshold((1, 2, 3), 4) is True
    assert below_threshold((1, 5, 3), 4) is False


def test_r1_lista_com_elemento_nao_comparavel_levanta_typeerror():
    # Comparação str >= int não é suportada pelo Python 3
    with pytest.raises(TypeError):
        below_threshold([1, "a", 3], 10)


def test_r1_threshold_nao_numerico_levanta_typeerror():
    with pytest.raises(TypeError):
        below_threshold([1, 2], "10")


def test_r1_lista_none_levanta_typeerror():
    # Iterar sobre None não é suportado
    with pytest.raises(TypeError):
        below_threshold(None, 10)


def test_r1_threshold_none_levanta_typeerror_com_lista_nao_vazia():
    with pytest.raises(TypeError):
        below_threshold([1, 2], None)


def test_r1_threshold_none_com_lista_vazia_retorna_true():
    # Laço não executa, nenhuma comparação é feita
    assert below_threshold([], None) is True
