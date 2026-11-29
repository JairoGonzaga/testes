import pytest
from alvo import string_xor


# ---------------------------------------------------------------------------
# R1 — XOR binário bit a bit sobre duas strings de '0' e '1',
#      retornando o resultado como string.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo documentado na docstring original
    assert string_xor('010', '110') == '100'


def test_r1_ambos_zeros_produz_zero():
    # Caminho do if (i == j) com i == j == '0'
    assert string_xor('0', '0') == '0'


def test_r1_ambos_uns_produz_zero():
    # Caminho do if (i == j) com i == j == '1'
    assert string_xor('1', '1') == '0'


def test_r1_zero_e_um_produz_um():
    # Caminho do else (i != j) com i='0', j='1'
    assert string_xor('0', '1') == '1'


def test_r1_um_e_zero_produz_um():
    # Caminho do else (i != j) com i='1', j='0'
    assert string_xor('1', '0') == '1'


def test_r1_todas_as_combinacoes_de_um_bit():
    # Tabela verdade completa do XOR de 1 bit
    casos = [
        ('0', '0', '0'),
        ('0', '1', '1'),
        ('1', '0', '1'),
        ('1', '1', '0'),
    ]
    for a, b, esperado in casos:
        assert string_xor(a, b) == esperado, f"falhou para ({a!r}, {b!r})"


def test_r1_strings_identicas_produzem_todos_zeros():
    # Quando a == b, o resultado é uma string só de zeros
    assert string_xor('101010', '101010') == '000000'


def test_r1_strings_complementares_produzem_todos_uns():
    # Quando b é o complemento bit a bit de a, o resultado é só uns
    assert string_xor('1100', '0011') == '1111'


def test_r1_resultado_preserva_comprimento_das_entradas():
    # Strings de mesmo comprimento -> resultado do mesmo comprimento
    a, b = '1011001', '0110111'
    resultado = string_xor(a, b)
    assert len(resultado) == len(a) == len(b)
    assert resultado == '1101110'


def test_r1_resultado_contem_apenas_0_e_1():
    resultado = string_xor('110101', '011010')
    assert set(resultado) <= {'0', '1'}


def test_r1_resultado_e_tipo_str():
    assert isinstance(string_xor('01', '10'), str)


def test_r1_entrada_a_mais_longa_e_truncada_pelo_zip():
    # zip() para no menor iterável: o excedente de 'a' é descartado
    assert string_xor('10101', '10') == '00'


def test_r1_entrada_b_mais_longa_e_truncada_pelo_zip():
    # zip() para no menor iterável: o excedente de 'b' é descartado
    assert string_xor('10', '10101') == '00'


def test_r1_entrada_a_vazia_retorna_string_vazia():
    # Limite inferior: iteração vazia não gera caracteres
    assert string_xor('', '101') == ''


def test_r1_entrada_b_vazia_retorna_string_vazia():
    # Limite inferior: iteração vazia não gera caracteres
    assert string_xor('101', '') == ''


def test_r1_ambas_vazias_retornam_string_vazia():
    assert string_xor('', '') == ''


def test_r1_um_caractere_em_cada_lado_do_limite_de_igualdade():
    # Fronteira do if i == j: pares iguais e pares diferentes adjacentes
    assert string_xor('0', '0') == '0'
    assert string_xor('0', '1') == '1'


def test_r1_entrada_longa_com_padrao_alternado():
    a = '01' * 50
    b = '10' * 50
    assert string_xor(a, b) == '1' * 100


def test_r1_entrada_longa_com_padrao_identico():
    a = '1' * 200
    assert string_xor(a, a) == '0' * 200


def test_r1_xor_e_comutativo():
    # Propriedade observada no comportamento atual: string_xor(a,b) == string_xor(b,a)
    a, b = '110010', '011101'
    assert string_xor(a, b) == string_xor(b, a) == '101111'


def test_r1_xor_com_zeros_e_identidade():
    # Propriedade: a XOR 0...0 == a
    assert string_xor('10110', '00000') == '10110'


def test_r1_xor_com_uns_inverte_os_bits():
    # Propriedade: a XOR 1...1 == complemento de a
    assert string_xor('10110', '11111') == '01001'


def test_r1_xor_de_resultado_com_a_recupera_b():
    # Propriedade: (a XOR b) XOR a == b
    a, b = '101101', '011010'
    intermediario = string_xor(a, b)
    assert string_xor(intermediario, a) == b


def test_r1_caracteres_invalidos_nao_geram_excecao_e_seguem_a_regra_do_else():
    # Entradas fora de {'0','1'} não são validadas pelo código atual:
    # qualquer caractere diferente de seu par cai no ramo else e vira '1'.
    assert string_xor('a', 'a') == '0'
    assert string_xor('a', 'b') == '1'
    assert string_xor('2', '2') == '0'
    assert string_xor('2', '0') == '1'


def test_r1_string_vazia_com_caractere_invalido_do_outro_lado():
    assert string_xor('', 'x') == ''


def test_r1_entradas_com_espacos_seguem_a_regra_do_else():
    # Espaço igual a espaço -> '0'; espaço diferente de '1' -> '1'
    assert string_xor(' ', ' ') == '0'
    assert string_xor(' ', '1') == '1'


def test_r1_nao_modifica_as_entradas():
    # Strings são imutáveis em Python; confirma que o retorno não altera os argumentos
    a, b = '1010', '0110'
    string_xor(a, b)
    assert a == '1010'
    assert b == '0110'
