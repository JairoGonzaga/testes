import pytest

from alvo import add


# R1 — Exemplos da docstring
def test_r1_exemplo_docstring_2_3():
    assert add(2, 3) == 5


def test_r1_exemplo_docstring_5_7():
    assert add(5, 7) == 12


# R1 — Caminho único (soma direta, sem ramificações)
def test_r1_zero_zero():
    assert add(0, 0) == 0


def test_r1_zero_a_direita():
    assert add(7, 0) == 7


def test_r1_zero_a_esquerda():
    assert add(0, 7) == 7


def test_r1_inteiros_positivos():
    assert add(1, 1) == 2


def test_r1_inteiros_negativos():
    assert add(-2, -3) == -5


def test_r1_positivo_mais_negativo_resultado_negativo():
    assert add(2, -5) == -3


def test_r1_negativo_mais_positivo_resultado_positivo():
    assert add(-2, 5) == 3


def test_r1_cancelamento_resulta_zero():
    assert add(10, -10) == 0


def test_r1_comutatividade():
    assert add(4, 9) == add(9, 4) == 13


def test_r1_argumentos_grandes():
    assert add(10**18, 10**18) == 2 * 10**18


def test_r1_inteiros_muito_grandes_python_sem_overflow():
    big = 10**100
    assert add(big, big) == 2 * big


# R1 — Entradas não inteiras (comportamento atual: o código apenas executa '+')
def test_r1_float_mais_int_retorna_float():
    resultado = add(1.5, 2)
    assert resultado == 3.5
    assert isinstance(resultado, float)


def test_r1_dois_floats():
    assert add(0.1, 0.2) == pytest.approx(0.3)
    assert add(2.0, 3.0) == 5.0


def test_r1_concatenacao_de_strings():
    assert add("ab", "cd") == "abcd"


def test_r1_concatenacao_de_listas():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_tupla_mais_tupla():
    assert add((1,), (2, 3)) == (1, 2, 3)


def test_r1_bool_soma_como_inteiro():
    assert add(True, True) == 2
    assert add(True, False) == 1


def test_r1_tipos_incompativeis_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1, "2")


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        add(None, 1)


def test_r1_argumento_ausente_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1)


def test_r1_argumentos_extras_levantam_typeerror():
    with pytest.raises(TypeError):
        add(1, 2, 3)
