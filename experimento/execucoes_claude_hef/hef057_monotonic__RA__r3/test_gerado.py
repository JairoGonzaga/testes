import pytest
from alvo import monotonic


# R1 - Exemplos da docstring


def test_r1_exemplo_docstring_crescente():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_docstring_nao_monotonica():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_docstring_decrescente():
    assert monotonic([4, 1, 0, -10]) is True


# R1 - Caminho: primeira condição verdadeira (l == sorted(l))


def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3]) is True


def test_r1_crescente_com_repeticoes():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_todos_iguais_satisfaz_crescente_e_decrescente():
    assert monotonic([5, 5, 5, 5]) is True


# R1 - Caminho: segunda condição verdadeira (l == sorted(l, reverse=True))


def test_r1_decrescente_estrito():
    assert monotonic([3, 2, 1]) is True


def test_r1_decrescente_com_repeticoes():
    assert monotonic([9, 7, 7, 3, 3]) is True


# R1 - Caminho: nenhuma condição verdadeira -> retorna False


def test_r1_oscilante_retorna_false():
    assert monotonic([1, 3, 2]) is False


def test_r1_pico_no_meio_retorna_false():
    assert monotonic([1, 5, 2, 6]) is False


def test_r1_vale_no_meio_retorna_false():
    assert monotonic([5, 1, 4]) is False


def test_r1_quase_crescente_com_um_elemento_fora_da_ordem():
    # Ordenada exceto pelo último elemento
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_quase_decrescente_com_um_elemento_fora_da_ordem():
    assert monotonic([3, 2, 1, 2]) is False


# R1 - Valores-limite: tamanho da lista


def test_r1_lista_vazia_retorna_true():
    assert monotonic([]) is True


def test_r1_um_elemento_retorna_true():
    assert monotonic([42]) is True


def test_r1_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais():
    assert monotonic([7, 7]) is True


# R1 - Valores-limite: números negativos, zero e ponto flutuante


def test_r1_negativos_crescentes():
    assert monotonic([-10, -5, -1]) is True


def test_r1_negativos_decrescentes():
    assert monotonic([-1, -5, -10]) is True


def test_r1_cruzando_zero_crescente():
    assert monotonic([-2, -1, 0, 1, 2]) is True


def test_r1_cruzando_zero_nao_monotonica():
    assert monotonic([-2, 1, 0, 2]) is False


def test_r1_floats_crescentes():
    assert monotonic([0.1, 0.2, 0.30000001]) is True


def test_r1_floats_decrescentes():
    assert monotonic([1.5, 1.0, -0.5]) is True


def test_r1_floats_nao_monotonicos():
    assert monotonic([0.1, 0.3, 0.2]) is False


# R1 - Valores-limite: diferença mínima entre elementos (comparação estrita de valor)


def test_r1_diferenca_minima_inteiros_crescente():
    assert monotonic([1, 2]) is True


def test_r1_quase_igual_floats_nao_iguais():
    # 1.0 e 1.0000000000000002 são distintos: ordem crescente válida
    assert monotonic([1.0, 1.0000000000000002]) is True


# R1 - Tipos de elementos mistos (comparáveis)


def test_r1_inteiros_e_floats_misturados_crescente():
    assert monotonic([1, 1.5, 2, 3.0]) is True


def test_r1_inteiros_e_floats_misturados_nao_monotonica():
    assert monotonic([1, 2.5, 2, 3]) is False


def test_r1_tuplas_comparaveis_crescentes():
    assert monotonic([(1, 0), (1, 1), (2, 0)]) is True


def test_r1_strings_crescentes_lexicograficamente():
    assert monotonic(["a", "b", "c"]) is True


def test_r1_strings_decrescentes_lexicograficamente():
    assert monotonic(["c", "b", "a"]) is True


def test_r1_strings_nao_monotonicas():
    assert monotonic(["a", "c", "b"]) is False


# R1 - Entradas inválidas: elementos não comparáveis levantam TypeError


def test_r1_tipos_nao_comparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        monotonic([1, "2", 3])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic([1, None, 3])


# R1 - Entradas inválidas: argumento que não é lista


def test_r1_tupla_com_ordem_crescente_retorna_false():
    # Tupla nunca é igual a lista; sorted() retorna lista
    assert monotonic((1, 2, 3)) is False


def test_r1_tupla_vazia_retorna_false():
    assert monotonic(()) is False


def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        monotonic(5)


def test_r1_string_retorna_false():
    # str != sorted(str) (que retorna lista)
    assert monotonic("abc") is False


# R1 - Retorno sempre booleano


def test_r1_retorno_e_bool_para_crescente():
    assert type(monotonic([1, 2, 3])) is bool


def test_r1_retorno_e_bool_para_nao_monotonica():
    assert type(monotonic([1, 3, 2])) is bool
