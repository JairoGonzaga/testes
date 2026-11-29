import pytest

from alvo import add


# R1: comportamento descrito na docstring
def test_r1_docstring_exemplo_2_3():
    assert add(2, 3) == 5


def test_r1_docstring_exemplo_5_7():
    assert add(5, 7) == 12


# R1: caminho único do código (return x + y) — casos típicos
def test_r1_inteiros_positivos():
    assert add(10, 20) == 30


def test_r1_zero_como_primeiro_argumento():
    assert add(0, 7) == 7


def test_r1_zero_como_segundo_argumento():
    assert add(7, 0) == 7


def test_r1_ambos_zero():
    assert add(0, 0) == 0


def test_r1_negativos():
    assert add(-4, -6) == -10


def test_r1_positivo_mais_negativo_resulta_negativo():
    assert add(3, -10) == -7


def test_r1_negativo_mais_positivo_resulta_positivo():
    assert add(-10, 3) == -7 or add(-10, 3) == -7  # mantém o valor fixo
    assert add(-10, 3) == -7


def test_r1_resultado_zero_com_opostos():
    assert add(15, -15) == 0


def test_r1_comutatividade_no_comportamento_atual():
    assert add(4, 9) == add(9, 4) == 13


# R1: valores-limite de inteiros grandes (Python não tem overflow)
def test_r1_inteiros_grandes_positivos():
    assert add(10**18, 10**18) == 2 * 10**18


def test_r1_inteiros_grandes_negativos():
    assert add(-(10**18), -(10**18)) == -2 * 10**18


def test_r1_inteiros_grandes_com_sinais_opostos_cancelam():
    assert add(10**30, -(10**30)) == 0


def test_r1_inteiro_grande_mais_um():
    assert add(2**63 - 1, 1) == 2**63


# R1: entradas inválidas — o código não valida tipos, então o comportamento
# atual é propagar a operação de "+" do Python
def test_r1_floats_retornam_float():
    assert add(1.5, 2.25) == 3.75


def test_r1_int_mais_float_retorna_float():
    resultado = add(2, 0.5)
    assert resultado == 2.5
    assert isinstance(resultado, float)


def test_r1_strings_concatenam():
    assert add("ab", "cd") == "abcd"


def test_r1_listas_concatenam():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_tuplas_concatenam():
    assert add((1,), (2, 3)) == (1, 2, 3)


def test_r1_int_mais_string_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1, "2")


def test_r1_string_mais_int_levanta_typeerror():
    with pytest.raises(TypeError):
        add("1", 2)


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        add(None, 1)


def test_r1_argumentos_faltando_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1)


def test_r1_argumentos_demais_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1, 2, 3)
