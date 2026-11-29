import pytest

from alvo import string_sequence


# R1 — Retorna números separados por espaço, de 0 até n (inclusive).

def test_r1_zero_retorna_apenas_zero():
    assert string_sequence(0) == '0'


def test_r1_cinco_retorna_sequencia_de_0_a_5():
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_um_retorna_zero_e_um():
    assert string_sequence(1) == '0 1'


def test_r1_dois_retorna_zero_a_dois():
    assert string_sequence(2) == '0 1 2'


def test_r1_dez_retorna_sequencia_completa():
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_quantidade_de_elementos_é_n_mais_um():
    for n in range(0, 20):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_é_espaço_simples():
    resultado = string_sequence(3)
    assert ' ' in resultado
    assert '  ' not in resultado
    assert ',' not in resultado
    assert resultado == '0 1 2 3'


def test_r1_sem_espaco_no_inicio_ou_fim():
    for n in range(0, 10):
        resultado = string_sequence(n)
        assert not resultado.startswith(' ')
        assert not resultado.endswith(' ')


def test_r1_elementos_são_inteiros_consecutivos_crescentes():
    for n in range(0, 15):
        partes = string_sequence(n).split(' ')
        assert partes == [str(i) for i in range(n + 1)]


def test_r1_retorno_é_do_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(7), str)


def test_r1_valor_limite_inferior_zero_nao_gera_negativos():
    resultado = string_sequence(0)
    assert '-' not in resultado


def test_r1_valor_limite_grande_mantem_formato():
    resultado = string_sequence(100)
    partes = resultado.split(' ')
    assert len(partes) == 101
    assert partes[0] == '0'
    assert partes[-1] == '100'


def test_r1_n_negativo_retorna_string_vazia():
    # Comportamento atual: range(n + 1) é vazio para n < -1 e
    # range(0) é vazio para n == -1, resultando em string vazia.
    assert string_sequence(-1) == ''
    assert string_sequence(-5) == ''


def test_r1_n_negativo_limite_menos_dois_retorna_vazio():
    assert string_sequence(-2) == ''
