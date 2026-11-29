import pytest

from alvo import string_sequence


# R1 — Retorna uma string com os números de 0 até n (inclusive), separados por espaço.


def test_r1_exemplo_docstring_zero():
    # Exemplo da docstring: n = 0
    assert string_sequence(0) == '0'


def test_r1_exemplo_docstring_cinco():
    # Exemplo da docstring: n = 5
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_n_um_limite_inferior_positivo():
    # Valor-limite logo acima de zero
    assert string_sequence(1) == '0 1'


def test_r1_n_dois():
    assert string_sequence(2) == '0 1 2'


def test_r1_n_dez():
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_n_grande_sequencia_sem_lacunas():
    esperado = ' '.join(str(i) for i in range(101))
    assert string_sequence(100) == esperado


def test_r1_inclui_o_proprio_n():
    # Confirma que o limite superior é inclusivo
    resultado = string_sequence(7).split(' ')
    assert resultado[-1] == '7'
    assert len(resultado) == 8


def test_r1_comeca_em_zero():
    assert string_sequence(4).split(' ')[0] == '0'


def test_r1_separador_e_espaco_simples():
    resultado = string_sequence(3)
    assert resultado == '0 1 2 3'
    assert '  ' not in resultado
    assert ',' not in resultado


def test_r1_tipo_de_retorno_e_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(5), str)


def test_r1_sem_espaco_inicial_ou_final():
    resultado = string_sequence(5)
    assert not resultado.startswith(' ')
    assert not resultado.endswith(' ')


def test_r1_quantidade_de_elementos_e_n_mais_um():
    for n in (0, 1, 2, 5, 13):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_entrada_negativa_retorna_string_vazia():
    # Comportamento atual com n < 0: range(n + 1) é vazio, o join resulta em ''
    assert string_sequence(-1) == ''


def test_r1_entrada_muito_negativa_retorna_string_vazia():
    assert string_sequence(-10) == ''
