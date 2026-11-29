import pytest

from alvo import add


# R1 — Comportamento descrito na docstring

def test_r1_exemplo_docstring_2_mais_3():
    assert add(2, 3) == 5


def test_r1_exemplo_docstring_5_mais_7():
    assert add(5, 7) == 12


# Caminho único do código: retorno de x + y

def test_r1_inteiros_positivos():
    assert add(10, 20) == 30


def test_r1_zero_como_primeiro_operando():
    assert add(0, 7) == 7


def test_r1_zero_como_segundo_operando():
    assert add(7, 0) == 7


def test_r1_ambos_zero():
    assert add(0, 0) == 0


def test_r1_negativo_com_positivo_resultado_positivo():
    assert add(-2, 5) == 3


def test_r1_negativo_com_positivo_resultado_negativo():
    assert add(-5, 2) == -3


def test_r1_dois_negativos():
    assert add(-4, -6) == -10


def test_r1_soma_resulta_em_zero_com_opostos():
    assert add(9, -9) == 0


def test_r1_comutatividade_fixada():
    assert add(3, 8) == add(8, 3) == 11


def test_r1_valores_grandes():
    assert add(10**12, 10**12) == 2 * 10**12


def test_r1_inteiro_limite_inferior_de_int64():
    assert add(-(2**63), 0) == -(2**63)


def test_r1_inteiro_limite_superior_de_int64():
    assert add(2**63 - 1, 0) == 2**63 - 1


def test_r1_ultrapassa_limite_int64_sem_overflow():
    # Python usa inteiros de precisão arbitrária
    assert add(2**63 - 1, 1) == 2**63


def test_r1_resultado_negativo_grande():
    assert add(-(10**15), -(10**15)) == -2 * 10**15


# Entradas de tipos não inteiros (o código apenas aplica "+")

def test_r1_floats_somados_normalmente():
    assert add(1.5, 2.25) == 3.75


def test_r1_int_com_float_retorna_float():
    resultado = add(2, 0.5)
    assert resultado == 2.5
    assert isinstance(resultado, float)


def test_r1_strings_concatenadas():
    assert add("ab", "cd") == "abcd"


def test_r1_listas_concatenadas():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_tuplas_concatenadas():
    assert add((1,), (2, 3)) == (1, 2, 3)


def test_r1_string_com_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        add("2", 3)


def test_r1_inteiro_com_string_levanta_typeerror():
    with pytest.raises(TypeError):
        add(2, "3")


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        add(None, 1)


def test_r1_lista_com_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        add([1], 2)


def test_r1_argumento_ausente_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1)


def test_r1_argumentos_em_excesso_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1, 2, 3)
