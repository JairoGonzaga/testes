import pytest

from alvo import string_sequence


# R1 — Retorna uma string com números separados por espaço, de 0 até n inclusive.

def test_r1_n_zero_retorna_somente_zero():
    # Exemplo da docstring: string_sequence(0) == '0'
    assert string_sequence(0) == "0"


def test_r1_n_cinco_retorna_sequencia_de_0_a_5():
    # Exemplo da docstring: string_sequence(5) == '0 1 2 3 4 5'
    assert string_sequence(5) == "0 1 2 3 4 5"


def test_r1_n_um_retorna_0_e_1():
    # Fronteira logo acima de zero: o limite superior é inclusivo
    assert string_sequence(1) == "0 1"


def test_r1_n_dois_retorna_0_1_2():
    assert string_sequence(2) == "0 1 2"


def test_r1_inclui_o_limite_superior_n():
    # Verifica que n aparece na saída (inclusivo)
    resultado = string_sequence(7)
    assert resultado.split(" ")[-1] == "7"


def test_r1_comeca_sempre_em_zero():
    # A sequência começa em 0
    resultado = string_sequence(10)
    assert resultado.split(" ")[0] == "0"


def test_r1_numeros_separados_por_espaco_simples():
    # Delimitador é exatamente um espaço entre os números
    assert string_sequence(3) == "0 1 2 3"
    assert "  " not in string_sequence(10)


def test_r1_sequencia_consecutiva_sem_lacunas():
    # Os números são consecutivos de 0 a n
    n = 12
    esperado = " ".join(str(i) for i in range(n + 1))
    assert string_sequence(n) == esperado


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(4), str)


def test_r1_quantidade_de_elementos_é_n_mais_um():
    # Para n, existem n + 1 números (de 0 a n inclusive)
    n = 9
    assert len(string_sequence(n).split(" ")) == n + 1
