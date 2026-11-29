import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_test():
    assert encode('test') == 'TGST'


def test_r1_exemplo_docstring_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 - Troca de caixa (swapcase) em todas as letras
# ---------------------------------------------------------------------------

def test_r1_troca_caixa_consoantes_minusculas():
    # 'bcdfg' não contém vogais; deve apenas inverter a caixa
    assert encode('bcdfg') == 'BCDFG'


def test_r1_troca_caixa_consoantes_maiusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_troca_caixa_mista_consoantes():
    assert encode('BcDfG') == 'bCdFg'


# ---------------------------------------------------------------------------
# R1 - Substituição de vogais (+2 posições no alfabeto)
# ---------------------------------------------------------------------------

def test_r1_vogal_a_minuscula_vira_c_maiuscula():
    # 'a' -> swapcase -> 'A' -> +2 -> 'C'
    assert encode('a') == 'C'


def test_r1_vogal_e_minuscula_vira_g_maiuscula():
    assert encode('e') == 'G'


def test_r1_vogal_i_minuscula_vira_k_maiuscula():
    assert encode('i') == 'K'


def test_r1_vogal_o_minuscula_vira_q_maiuscula():
    assert encode('o') == 'Q'


def test_r1_vogal_u_minuscula_vira_w_maiuscula():
    assert encode('u') == 'W'


def test_r1_vogal_a_maiuscula_vira_c_minuscula():
    # 'A' -> swapcase -> 'a' -> +2 -> 'c'
    assert encode('A') == 'c'


def test_r1_vogal_e_maiuscula_vira_g_minuscula():
    assert encode('E') == 'g'


def test_r1_vogal_i_maiuscula_vira_k_minuscula():
    assert encode('I') == 'k'


def test_r1_vogal_o_maiuscula_vira_q_minuscula():
    assert encode('O') == 'q'


def test_r1_vogal_u_maiuscula_vira_w_minuscula():
    assert encode('U') == 'w'


def test_r1_todas_as_vogais_minusculas():
    assert encode('aeiou') == 'CGKQW'


def test_r1_todas_as_vogais_maiusculas():
    assert encode('AEIOU') == 'cgkqw'


def test_r1_vogais_mistas_caixa():
    assert encode('aEiOu') == 'CgKqW'


# ---------------------------------------------------------------------------
# R1 - Limites das vogais: letras próximas às vogais não devem ser substituídas
# (comparação "i in vowels" - valores vizinhos no alfabeto)
# ---------------------------------------------------------------------------

def test_r1_consoante_logo_antes_de_a_nao_substituida():
    # '`' não é letra; testamos letras vizinhas reais: 'b' (antes de 'c' etc.)
    # 'z' e 'b' são vizinhas de vogais em ordem alfabética, não devem mudar além da caixa
    assert encode('b') == 'B'


def test_r1_consoante_logo_depois_de_a_nao_substituida():
    assert encode('b') == 'B'


def test_r1_letras_vizinhas_das_vogais_apenas_trocam_caixa():
    # d (vizinha de e), f, h (vizinha de i), j, n (vizinha de o), p, v (vizinha de u), x
    assert encode('dfhjnpvx') == 'DFHJNPVX'


def test_r1_letras_vizinhas_das_vogais_maiusculas_apenas_trocam_caixa():
    assert encode('DFHJNPVX') == 'dfhjnpvx'


def test_r1_y_nao_e_vogal():
    # 'y' não está na lista de vogais; apenas troca de caixa
    assert encode('y') == 'Y'
    assert encode('Y') == 'y'


def test_r1_vogal_substituida_apos_swapcase_nao_gera_nova_vogal():
    # 'a' -> 'C' (não vogal); 'u' -> 'W' (não vogal); garante que a checagem
    # de vogal ocorre sobre a mensagem já com caixa trocada
    assert encode('au') == 'CW'


# ---------------------------------------------------------------------------
# R1 - Caminhos de entrada: vazio, espaços, pontuação, dígitos e não-letras
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_string_vazia():
    assert encode('') == ''


def test_r1_apenas_espacos_preservados():
    assert encode('   ') == '   '


def test_r1_espacos_preservados_entre_palavras():
    assert encode('a e') == 'C G'


def test_r1_pontuacao_preservada():
    assert encode('a.e!') == 'C.G!'


def test_r1_digitos_preservados():
    assert encode('123') == '123'


def test_r1_digitos_e_vogais_misturados():
    assert encode('a1e2') == 'C1G2'


def test_r1_caracteres_especiais_preservados():
    assert encode('@#$%') == '@#$%'


def test_r1_quebra_de_linha_e_tabulacao_preservadas():
    assert encode('a\te\n') == 'C\tG\n'


# ---------------------------------------------------------------------------
# R1 - Caracteres não ASCII (comportamento atual: não são vogais, só swapcase)
# ---------------------------------------------------------------------------

def test_r1_letra_acentuada_nao_e_vogal_apenas_troca_caixa():
    # 'á' não está em "aeiouAEIOU"; swapcase gera 'Á'
    assert encode('á') == 'Á'


def test_r1_letra_acentuada_maiuscula_apenas_troca_caixa():
    assert encode('Á') == 'á'


def test_r1_unicode_nao_latino_apenas_troca_caixa():
    assert encode('ß') == 'SS'


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: tipo não string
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


def test_r1_entrada_bytes_levanta_attribute_error():
    # bytes não possui swapcase() compatível com o uso de vowels_replace (str)
    with pytest.raises((AttributeError, TypeError, KeyError)):
        encode(b'abc')


# ---------------------------------------------------------------------------
# R1 - Mensagens longas e repetição
# ---------------------------------------------------------------------------

def test_r1_mensagem_longa_com_vogais_repetidas():
    entrada = 'a' * 1000
    assert encode(entrada) == 'C' * 1000


def test_r1_mensagem_longa_mista():
    entrada = 'test' * 250
    assert encode(entrada) == 'TGST' * 250


def test_r1_resultado_preserva_comprimento():
    entrada = 'Hello World, this is a test!'
    assert len(encode(entrada)) == len(entrada)
