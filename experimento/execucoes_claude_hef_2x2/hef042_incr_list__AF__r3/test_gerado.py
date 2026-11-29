import pytest
from alvo import incr_list


# R1 — Retorna uma lista com cada elemento incrementado em 1.

def test_r1_exemplo_da_docstring_inteiros_simples():
    # Verifica o primeiro exemplo da docstring.
    assert incr_list([1, 2, 3]) == [2, 3, 4]


def test_r1_exemplo_da_docstring_com_repeticoes_e_zero():
    # Verifica o segundo exemplo da docstring (valores repetidos, zero e valor grande).
    assert incr_list([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [6, 4, 6, 3, 4, 4, 10, 1, 124]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Lista vazia: nenhum elemento a incrementar, resultado deve ser lista vazia.
    assert incr_list([]) == []


def test_r1_lista_com_um_elemento():
    # Caso mínimo de lista com um único elemento.
    assert incr_list([7]) == [8]


def test_r1_retorna_nova_lista_com_mesmo_tamanho():
    # O resultado deve ter o mesmo número de elementos que a entrada.
    entrada = [1, 2, 3, 4]
    resultado = incr_list(entrada)
    assert isinstance(resultado, list)
    assert len(resultado) == len(entrada)


def test_r1_incrementa_negativos_e_zero():
    # Valores negativos e zero também devem ser incrementados em 1.
    assert incr_list([-1, 0, -5]) == [0, 1, -4]


def test_r1_preserva_ordem_dos_elementos():
    # A posição de cada elemento deve ser mantida no resultado.
    assert incr_list([3, 1, 2]) == [4, 2, 3]


def test_r1_nao_altera_lista_original():
    # A entrada não deve ser mutada pela função (resultado esperado é uma lista de valores incrementados).
    entrada = [1, 2, 3]
    resultado = incr_list(entrada)
    assert resultado == [2, 3, 4]
    assert entrada == [1, 2, 3]
