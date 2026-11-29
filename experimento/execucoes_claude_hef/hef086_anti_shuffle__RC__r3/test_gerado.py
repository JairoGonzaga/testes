import pytest
from alvo import anti_shuffle


# R1 — Ordenação dos caracteres de cada palavra por valor ASCII,
# mantendo a ordem das palavras e os espaços.

def test_r1_palavra_unica_ja_ordenada():
    # 'Hi' já está em ordem ASCII ('H' = 72, 'i' = 105)
    assert anti_shuffle('Hi') == 'Hi'


def test_r1_palavra_unica_fora_de_ordem():
    assert anti_shuffle('hello') == 'ehllo'


def test_r1_frase_com_pontuacao_e_maiusculas():
    assert anti_shuffle('Hello World!!!') == 'Hello !!!Wdlor'


def test_r1_maiusculas_vem_antes_de_minusculas_ascii():
    # 'B' (66) < 'a' (97): maiúsculas ordenam antes de minúsculas
    assert anti_shuffle('ba') == 'ab'
    assert anti_shuffle('aB') == 'Ba'


def test_r1_ordenacao_por_codigo_ascii_de_simbolos():
    # '!' (33) < '0' (48) < 'A' (65) < 'a' (97)
    assert anti_shuffle('a0A!') == '!0Aa'


def test_r1_caracteres_repetidos():
    assert anti_shuffle('mississippi') == 'iiiimppssss'


# R1 — Preservação de espaços e ordem das palavras.

def test_r1_preserva_ordem_das_palavras():
    assert anti_shuffle('zyx abc') == 'xyz abc'


def test_r1_preserva_espacos_simples_entre_palavras():
    assert anti_shuffle('cba fed') == 'abc def'


def test_r1_preserva_espacos_consecutivos():
    # split(' ') gera strings vazias que são reinseridas pelo join
    assert anti_shuffle('ba  dc') == 'ab  cd'


def test_r1_preserva_espaco_inicial():
    assert anti_shuffle(' ba') == ' ab'


def test_r1_preserva_espaco_final():
    assert anti_shuffle('ba ') == 'ab '


def test_r1_preserva_multiplos_espacos_iniciais_e_finais():
    assert anti_shuffle('  ba  ') == '  ab  '


# R1 — Valores-limite de entrada.

def test_r1_string_vazia():
    # ''.split(' ') == [''] -> sorted('') -> '' ; resultado ''
    assert anti_shuffle('') == ''


def test_r1_apenas_um_espaco():
    assert anti_shuffle(' ') == ' '


def test_r1_apenas_varios_espacos():
    assert anti_shuffle('   ') == '   '


def test_r1_um_unico_caractere():
    assert anti_shuffle('z') == 'z'


def test_r1_um_caractere_seguido_de_espaco():
    assert anti_shuffle('z ') == 'z '


def test_r1_tabulacao_nao_e_separador():
    # Apenas ' ' (espaço) separa palavras; '\t' faz parte da palavra
    assert anti_shuffle('b\ta') == '\tab'


def test_r1_quebra_de_linha_nao_e_separador():
    assert anti_shuffle('b\na') == '\nab'


# R1 — Caracteres não ASCII (ordenação por código Unicode, que coincide
# com ASCII nos primeiros 128 pontos de código).

def test_r1_caracteres_acentuados_ordenados_por_codigo():
    # 'é' = U+00E9 (233), 'a' = 97, 'b' = 98
    assert anti_shuffle('éab') == 'abé'


def test_r1_digitos_ordenam_antes_de_letras():
    assert anti_shuffle('9a0') == '09a'


# Entradas inválidas: o código assume str e chama s.split(' ').
# Os testes fixam a exceção levantada atualmente.

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        anti_shuffle(['ba', 'dc'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.split(' ') com str como separador levanta TypeError
    with pytest.raises(TypeError):
        anti_shuffle(b'ba dc')
