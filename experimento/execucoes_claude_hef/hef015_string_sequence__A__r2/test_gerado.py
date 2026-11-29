import pytest

from alvo import string_sequence


# R1 — Retorna uma string com os números de 0 até n (inclusive), separados por espaço.

def test_r1_exemplo_zero():
    # Exemplo da docstring: n = 0 gera apenas "0".
    assert string_sequence(0) == "0"


def test_r1_exemplo_cinco():
    # Exemplo da docstring: n = 5 gera "0 1 2 3 4 5".
    assert string_sequence(5) == "0 1 2 3 4 5"


def test_r1_n_um_fronteira_inferior_positiva():
    # Fronteira logo acima de 0: deve incluir 0 e 1, separados por espaço.
    assert string_sequence(1) == "0 1"


def test_r1_n_dois_sequencia_crescente():
    # Verifica a sequência completa e a ordem crescente para n = 2.
    assert string_sequence(2) == "0 1 2"


def test_r1_inclui_limite_superior_n():
    # O valor n deve aparecer na saída (inclusivo).
    resultado = string_sequence(7)
    assert resultado.split(" ")[-1] == "7"


def test_r1_inclui_zero_como_primeiro_elemento():
    # A sequência começa em 0.
    assert string_sequence(4).split(" ")[0] == "0"


def test_r1_separador_e_espaco_simples():
    # Os números são delimitados por um único espaço, sem espaços extras ou quebras de linha.
    resultado = string_sequence(10)
    assert "  " not in resultado
    assert "\n" not in resultado
    assert resultado == " ".join(str(i) for i in range(11))


def test_r1_quantidade_de_elementos():
    # Para n, devem existir exatamente n + 1 números (de 0 a n, inclusive).
    n = 12
    assert len(string_sequence(n).split(" ")) == n + 1


def test_r1_sequencia_completa_para_valor_maior():
    # Verificação geral para um valor maior, comparando com a sequência esperada.
    n = 25
    esperado = " ".join(str(i) for i in range(n + 1))
    assert string_sequence(n) == esperado


def test_r1_retorna_tipo_str():
    # O retorno deve ser do tipo str.
    assert isinstance(string_sequence(3), str)
