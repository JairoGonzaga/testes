import pytest

from alvo import string_sequence


# R1 — Retorna uma string com os números de 0 até n (inclusive), separados por espaço.


def test_r1_exemplo_docstring_zero():
    # Exemplo literal da docstring: string_sequence(0) -> '0'
    assert string_sequence(0) == '0'


def test_r1_exemplo_docstring_cinco():
    # Exemplo literal da docstring: string_sequence(5) -> '0 1 2 3 4 5'
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_n_igual_a_um():
    # Valor-limite logo acima de zero: inclui 0 e 1
    assert string_sequence(1) == '0 1'


def test_r1_n_igual_a_dois():
    assert string_sequence(2) == '0 1 2'


def test_r1_n_igual_a_dez():
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_inclui_limite_superior_n():
    # n é inclusivo: o último elemento é exatamente n
    resultado = string_sequence(7)
    assert resultado.split(' ')[-1] == '7'


def test_r1_comeca_em_zero():
    # A sequência sempre começa em 0
    assert string_sequence(4).split(' ')[0] == '0'


def test_r1_quantidade_de_elementos_e_n_mais_um():
    # Para n, devem existir n + 1 elementos
    for n in range(0, 15):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_e_espaco_simples():
    # Elementos separados por exatamente um espaço, sem espaços extras
    resultado = string_sequence(3)
    assert resultado == '0 1 2 3'
    assert '  ' not in resultado
    assert not resultado.startswith(' ')
    assert not resultado.endswith(' ')


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(5), str)


def test_r1_sequencia_crescente_consecutiva():
    # Os valores são consecutivos e crescentes
    valores = [int(x) for x in string_sequence(12).split(' ')]
    assert valores == list(range(13))


def test_r1_numeros_sem_zeros_a_esquerda():
    # Números são representados na forma decimal padrão (ex.: '10', não '010')
    resultado = string_sequence(12).split(' ')
    assert '010' not in resultado
    assert resultado[10] == '10'
    assert resultado[11] == '11'
    assert resultado[12] == '12'


def test_r1_n_grande():
    # Valor maior, verificando o primeiro, o último e o tamanho
    resultado = string_sequence(100)
    partes = resultado.split(' ')
    assert partes[0] == '0'
    assert partes[-1] == '100'
    assert len(partes) == 101


def test_r1_n_negativo_retorna_zero_apenas():
    # Entrada fora do domínio natural: range(n + 1) fica vazio para n < -1,
    # e para n == -1 range(0) também é vazio. Comportamento atual: ''.
    assert string_sequence(-1) == ''
    assert string_sequence(-5) == ''


def test_r1_n_negativo_limite_menos_dois():
    # Valor-limite do lado negativo: n = -2 também produz string vazia
    assert string_sequence(-2) == ''
