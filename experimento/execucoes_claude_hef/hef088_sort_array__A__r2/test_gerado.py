import pytest
from alvo import sort_array


# R1 - Ordena crescente se soma(primeiro, último) for ímpar; decrescente se par.
# R1 - Retorna uma cópia e não altera o array original.
# R1 - Exemplos da docstring.


def test_r1_array_vazio_retorna_vazio():
    # Exemplo: sort_array([]) => []
    assert sort_array([]) == []


def test_r1_elemento_unico_retorna_o_mesmo_elemento():
    # Exemplo: sort_array([5]) => [5]
    # Soma primeiro+último = 5+5 = 10 (par) -> descrescente; resultado igual.
    assert sort_array([5]) == [5]


def test_r1_soma_impar_ordena_crescente_exemplo_docstring():
    # Exemplo: [2, 4, 3, 0, 1, 5] -> soma 2+5=7 (ímpar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_soma_par_ordena_decrescente_exemplo_docstring():
    # Exemplo: [2, 4, 3, 0, 1, 5, 6] -> soma 2+6=8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_r1_soma_impar_ordena_crescente_pequeno():
    # primeiro=1, último=2 -> soma 3 (ímpar) -> crescente
    assert sort_array([1, 2]) == [1, 2]


def test_r1_soma_impar_ordena_crescente_entrada_desordenada():
    # primeiro=3, último=2 -> soma 5 (ímpar) -> crescente
    assert sort_array([3, 1, 2]) == [1, 2, 3]


def test_r1_soma_par_ordena_decrescente_pequeno():
    # primeiro=2, último=2 -> soma 4 (par) -> decrescente
    assert sort_array([2, 1, 2]) == [2, 2, 1]


def test_r1_soma_par_com_zeros_ordena_decrescente():
    # primeiro=0, último=0 -> soma 0 (par) -> decrescente
    assert sort_array([0, 3, 1, 0]) == [3, 1, 0, 0]


def test_r1_soma_impar_com_zero_no_extremo_ordena_crescente():
    # primeiro=0, último=1 -> soma 1 (ímpar) -> crescente
    assert sort_array([0, 5, 2, 1]) == [0, 1, 2, 5]


def test_r1_nao_altera_array_original_soma_impar():
    original = [2, 4, 3, 0, 1, 5]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_nao_altera_array_original_soma_par():
    original = [2, 4, 3, 0, 1, 5, 6]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_retorna_copia_nova_nao_o_mesmo_objeto():
    original = [5]
    resultado = sort_array(original)
    assert resultado is not original


def test_r1_resultado_preserva_elementos_repetidos():
    # soma 1+1=2 (par) -> decrescente
    assert sort_array([1, 3, 3, 1]) == [3, 3, 1, 1]
