import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_test():
    assert encode('test') == 'TGST'


def test_r1_docstring_exemplo_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 — Inversão de caixa (swapcase) de todas as letras
# ---------------------------------------------------------------------------

def test_r1_swapcase_consoantes_minusculas_viram_maiusculas():
    assert encode('bcdfg') == 'BCDFG'


def test_r1_swapcase_consoantes_maiusculas_viram_minusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_swapcase_mistura_de_caixa_em_consoantes():
    assert encode('bCdF') == 'BcDf'


# ---------------------------------------------------------------------------
# R1 — Substituição de vogais: cada vogal minúscula por chr(ord+2)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("vogal, esperado", [
    ('a', 'C'),  # a -> c (após swapcase vira 'A' -> 'C')
    ('e', 'G'),
    ('i', 'K'),
    ('o', 'Q'),
    ('u', 'W'),
])
def test_r1_vogal_minuscula_substituida_por_dois_a_frente(vogal, esperado):
    assert encode(vogal) == esperado


@pytest.mark.parametrize("vogal, esperado", [
    ('A', 'c'),
    ('E', 'g'),
    ('I', 'k'),
    ('O', 'q'),
    ('U', 'w'),
])
def test_r1_vogal_maiuscula_substituida_por_dois_a_frente(vogal, esperado):
    assert encode(vogal) == esperado


def test_r1_todas_vogais_minusculas():
    assert encode('aeiou') == 'CGKQW'


def test_r1_todas_vogais_maiusculas():
    assert encode('AEIOU') == 'cgkqw'


def test_r1_vogais_mistas_caixa():
    assert encode('aEiOu') == 'CgKqW'


# ---------------------------------------------------------------------------
# R1 — Vogais são substituídas APÓS o swapcase (efeito de ordem)
# ---------------------------------------------------------------------------

def test_r1_vogal_minuscula_vira_maiuscula_antes_da_substituicao():
    # 'a' -> swapcase 'A' -> 'C' (maiúscula, não 'c')
    assert encode('a') == 'C'


def test_r1_vogal_maiuscula_vira_minuscula_antes_da_substituicao():
    # 'A' -> swapcase 'a' -> 'c' (minúscula, não 'C')
    assert encode('A') == 'c'


# ---------------------------------------------------------------------------
# R1 — Consoantes não são alteradas exceto pelo swapcase
# ---------------------------------------------------------------------------

def test_r1_consoante_nao_eh_substituida():
    assert encode('b') == 'B'
    assert encode('z') == 'Z'


def test_r1_letra_y_nao_eh_vogal():
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


# ---------------------------------------------------------------------------
# R1 — Limites do alfabeto (valores-limite de letras vizinhas às vogais)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_letra_a_e_vizinhas():
    # 'a' é a primeira vogal; letras adjacentes não são vogais
    assert encode('z') == 'Z'
    assert encode('b') == 'B'


def test_r1_limite_superior_letra_u_e_vizinhas():
    # 'u' é a última vogal; 'v' e 't' não são vogais
    assert encode('t') == 'T'
    assert encode('v') == 'V'


# ---------------------------------------------------------------------------
# R1 — Espaços, pontuação e dígitos passam inalterados
# ---------------------------------------------------------------------------

def test_r1_espaco_eh_preservado():
    assert encode('a b') == 'C B'


def test_r1_espacos_multiplos_preservados():
    assert encode('a  e') == 'C  G'


def test_r1_pontuacao_preservada():
    assert encode('a!e?') == 'C!G?'


def test_r1_digitos_preservados():
    assert encode('a1e2') == 'C1G2'


# ---------------------------------------------------------------------------
# R1 — Entradas limite de tamanho
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert encode('') == ''


def test_r1_um_unico_caractere_consoante():
    assert encode('x') == 'X'


def test_r1_um_unico_caractere_vogal():
    assert encode('e') == 'G'


def test_r1_string_longa_repetitiva():
    assert encode('a' * 1000) == 'C' * 1000


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(None)


def test_r1_entrada_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(123)


def test_r1_entrada_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        encode(['a', 'b'])


# ---------------------------------------------------------------------------
# R1 — Caracteres não ASCII (fixa o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_ascii_nao_vogal_eh_apenas_swapcased():
    assert encode('ç') == 'Ç'
    assert encode('Ç') == 'ç'


def test_r1_vogal_acentuada_nao_eh_substituida():
    # 'á' não está em "aeiouAEIOU", então não é substituída, apenas swapcased
    assert encode('á') == 'Á'
