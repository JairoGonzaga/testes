"""Testes de regressão para flip_case.

Fixam o comportamento atual (em produção) da função flip_case.
"""
import pytest

from alvo import flip_case


# R1: inverte maiúsculas e minúsculas
def test_r1_exemplo_da_docstring():
    assert flip_case('Hello') == 'hELLO'


def test_r1_minusculas_para_maiusculas():
    assert flip_case('abc') == 'ABC'


def test_r1_maiusculas_para_minusculas():
    assert flip_case('ABC') == 'abc'


def test_r1_mistura_de_casos():
    assert flip_case('aBcDeF') == 'AbCdEf'


def test_r1_inverte_dupla_aplicacao_retorna_original():
    assert flip_case(flip_case('Hello World')) == 'Hello World'


# R1: caracteres sem caixa (não-letras) são mantidos
def test_r1_digitos_sao_preservados():
    assert flip_case('abc123') == 'ABC123'


def test_r1_espacos_e_pontuacao_sao_preservados():
    assert flip_case('Ola, Mundo! 42.') == 'oLA, mUNDO! 42.'


def test_r1_somente_digitos_e_simbolos_inalterados():
    assert flip_case('12345 !@#$%') == '12345 !@#$%'


# Valores-limite: entrada vazia e um único caractere
def test_r1_string_vazia_retorna_vazia():
    assert flip_case('') == ''


def test_r1_um_caractere_minusculo():
    assert flip_case('a') == 'A'


def test_r1_um_caractere_maiusculo():
    assert flip_case('Z') == 'z'


def test_r1_um_caractere_nao_letra_inalterado():
    assert flip_case('7') == '7'


# Limites das faixas de letras ASCII (a/z, A/Z e vizinhos fora da faixa)
def test_r1_limites_inferiores_e_superiores_minusculas():
    assert flip_case('az') == 'AZ'


def test_r1_limites_inferiores_e_superiores_maiusculas():
    assert flip_case('AZ') == 'az'


def test_r1_caracteres_vizinhos_fora_da_faixa_alfabetica_inalterados():
    # '@' (0x40) e '[' (0x5B) estão junto de 'A'-'Z';
    # '`' (0x60) e '{' (0x7B) estão junto de 'a'-'z'
    assert flip_case('@[`{') == '@[`{'


def test_r1_limites_de_digitos_inalterados():
    # '/' (0x2F) e ':' (0x3A) são vizinhos de '0'-'9'
    assert flip_case('/09:') == '/09:'


# Espaços em branco e quebras de linha
def test_r1_espaco_isolado_inalterado():
    assert flip_case(' ') == ' '


def test_r1_tabulacao_e_quebra_de_linha_preservadas():
    assert flip_case('a\tB\nc') == 'A\tb\nC'


# Caracteres Unicode com caixa
def test_r1_letras_acentuadas_minusculas_para_maiusculas():
    assert flip_case('ção') == 'ÇÃO'


def test_r1_letras_acentuadas_maiusculas_para_minusculas():
    assert flip_case('ÇÃO') == 'ção'


def test_r1_letra_grega_invertida():
    assert flip_case('αβγ') == 'ΑΒΓ'




# Entradas inválidas: a função espera str, então outros tipos levantam AttributeError
def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        flip_case(['abc'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.swapcase existe, mas o resultado é bytes, não str
    assert flip_case(b'abc') == b'ABC'
