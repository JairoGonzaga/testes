"""Testes de regressão para string_sequence.

Fixam o comportamento atual da função. Qualquer mudança que altere a saída
para as entradas cobertas deve fazer algum teste falhar.
"""
import pytest

from alvo import string_sequence


# R1 — Sequência de números separados por espaço, de 0 até n (inclusive).

def test_r1_exemplo_docstring_zero():
    assert string_sequence(0) == '0'


def test_r1_exemplo_docstring_cinco():
    assert string_sequence(5) == '0 1 2 3 4 5'


def test_r1_n_um_gera_zero_e_um():
    assert string_sequence(1) == '0 1'


def test_r1_n_dois_gera_sequencia_completa():
    assert string_sequence(2) == '0 1 2'


def test_r1_n_tres_gera_sequencia_completa():
    assert string_sequence(3) == '0 1 2 3'


def test_r1_n_dez_gera_sequencia_completa():
    assert string_sequence(10) == '0 1 2 3 4 5 6 7 8 9 10'


def test_r1_inclui_limite_superior_n():
    resultado = string_sequence(7)
    assert resultado.split(' ')[-1] == '7'


def test_r1_inicia_em_zero():
    assert string_sequence(4).split(' ')[0] == '0'


def test_r1_quantidade_de_elementos_e_n_mais_um():
    for n in range(0, 15):
        assert len(string_sequence(n).split(' ')) == n + 1


def test_r1_separador_e_espaco_simples():
    resultado = string_sequence(4)
    assert ' ' in resultado
    assert '  ' not in resultado
    assert ',' not in resultado
    assert resultado == resultado.strip()


def test_r1_sem_espaco_no_inicio_ou_fim():
    for n in range(0, 12):
        resultado = string_sequence(n)
        assert not resultado.startswith(' ')
        assert not resultado.endswith(' ')


def test_r1_valores_sao_consecutivos_crescentes():
    for n in range(0, 12):
        valores = [int(x) for x in string_sequence(n).split(' ')]
        assert valores == list(range(n + 1))


def test_r1_retorna_tipo_str():
    assert isinstance(string_sequence(0), str)
    assert isinstance(string_sequence(5), str)


def test_r1_n_grande_mantem_formato():
    resultado = string_sequence(100)
    valores = resultado.split(' ')
    assert len(valores) == 101
    assert valores[0] == '0'
    assert valores[-1] == '100'


# Entradas de fronteira e inválidas: o código atual não valida entrada.
# range(n + 1) com n negativo produz lista vazia, então a saída é ''.

def test_r1_n_menos_um_retorna_string_vazia():
    assert string_sequence(-1) == ''


def test_r1_n_negativo_retorna_string_vazia():
    assert string_sequence(-5) == ''


@pytest.mark.parametrize("n", [-2, -10, -100])
def test_r1_negativos_retornam_string_vazia_parametrizado(n):
    assert string_sequence(n) == ''
