import pytest

from alvo import add


# R1 — Comportamento descrito na docstring

def test_r1_docstring_exemplo_2_mais_3():
    assert add(2, 3) == 5


def test_r1_docstring_exemplo_5_mais_7():
    assert add(5, 7) == 12


# Caminhos do código: a função tem um único caminho (retorno de x + y).
# Os casos abaixo fixam o comportamento atual para diferentes classes de entrada.

def test_r1_zero_mais_zero():
    assert add(0, 0) == 0


def test_r1_zero_a_esquerda():
    assert add(0, 7) == 7


def test_r1_zero_a_direita():
    assert add(7, 0) == 7


def test_r1_inteiros_negativos():
    assert add(-2, -3) == -5


def test_r1_negativo_com_positivo_resultado_negativo():
    assert add(-10, 3) == -7


def test_r1_negativo_com_positivo_resultado_positivo():
    assert add(-3, 10) == 7


def test_r1_anulacao_mutua_resulta_zero():
    assert add(5, -5) == 0


def test_r1_comutatividade_de_exemplo():
    assert add(2, 3) == add(3, 2)


def test_r1_inteiros_grandes():
    assert add(10**18, 10**18) == 2 * 10**18


def test_r1_inteiro_grande_com_negativo():
    assert add(10**20, -1) == 10**20 - 1


def test_r1_valores_limite_de_inteiro_64bit():
    max_i64 = 2**63 - 1
    min_i64 = -(2**63)
    assert add(max_i64, 1) == 2**63
    assert add(min_i64, -1) == -(2**63) - 1


def test_r1_soma_com_bool_trata_como_inteiro():
    # bool é subclasse de int; o código atual aceita e soma normalmente
    assert add(True, True) == 2
    assert add(True, 5) == 6


def test_r1_soma_de_float_com_int_preserva_float():
    assert add(2.5, 1) == 3.5


def test_r1_soma_de_floats():
    assert add(0.5, 0.25) == 0.75


def test_r1_soma_de_string_concatena():
    # Comportamento atual: sem validação de tipo, '+' concatena strings
    assert add("ab", "cd") == "abcd"


def test_r1_soma_de_lista_concatena():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_tipos_incompativeis_levantam_typeerror():
    # Comportamento atual: sem conversão implícita, int + str lança TypeError
    with pytest.raises(TypeError):
        add(1, "2")


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        add(None, 1)
    with pytest.raises(TypeError):
        add(1, None)


def test_r1_sem_argumentos_levanta_typeerror():
    with pytest.raises(TypeError):
        add()


def test_r1_argumento_faltante_levanta_typeerror():
    with pytest.raises(TypeError):
        add(1)


def test_r1_argumentos_extras_levantam_typeerror():
    with pytest.raises(TypeError):
        add(1, 2, 3)


def test_r1_argumentos_por_palavra_chave():
    assert add(x=2, y=3) == 5
    assert add(y=3, x=2) == 5


def test_r1_retorno_e_do_tipo_resultante_da_soma():
    assert isinstance(add(1, 2), int)
    assert isinstance(add(1.0, 2), float)
