import pytest

from alvo import string_sequence


# R1 — Retorna uma string com números separados por espaço, de 0 até n (inclusive).

def test_r1_n_zero_retorna_apenas_zero():
    # Exemplo da docstring: string_sequence(0) -> '0'
    assert string_sequence(0) == "0"


def test_r1_n_cinco_retorna_sequencia_de_zero_a_cinco():
    # Exemplo da docstring: string_sequence(5) -> '0 1 2 3 4 5'
    assert string_sequence(5) == "0 1 2 3 4 5"


def test_r1_n_um_retorna_zero_e_um():
    # Valor-limite logo acima de zero: inclui o próprio n
    assert string_sequence(1) == "0 1"


def test_r1_inclui_o_limite_superior_n():
    # Verifica que n é inclusivo: o último elemento é exatamente n
    resultado = string_sequence(3)
    assert resultado.split(" ")[-1] == "3"


def test_r1_sequencia_completa_sem_lacunas():
    # Verifica que todos os inteiros de 0 a n aparecem, em ordem crescente
    n = 10
    esperado = " ".join(str(i) for i in range(n + 1))
    assert string_sequence(n) == esperado


def test_r1_separador_e_espaco_simples():
    # Os números são delimitados por um único espaço, sem espaços extras
    resultado = string_sequence(4)
    assert resultado == "0 1 2 3 4"
    assert "  " not in resultado
    assert not resultado.startswith(" ")
    assert not resultado.endswith(" ")


def test_r1_retorna_do_tipo_str():
    # O retorno deve ser uma string
    assert isinstance(string_sequence(2), str)


@pytest.mark.parametrize("n", [0, 1, 2, 5, 9, 20])
def test_r1_quantidade_de_elementos_e_n_mais_um(n):
    # Para qualquer n válido, há exatamente n + 1 números na saída
    resultado = string_sequence(n)
    assert len(resultado.split(" ")) == n + 1
