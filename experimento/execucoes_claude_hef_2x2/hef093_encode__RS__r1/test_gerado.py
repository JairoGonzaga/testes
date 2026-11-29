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

def test_r1_troca_caixa_consoantes_minusculas_para_maiusculas():
    assert encode('bcdfg') == 'BCDFG'


def test_r1_troca_caixa_consoantes_maiusculas_para_minusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_troca_caixa_mista_consoantes():
    assert encode('bCdFg') == 'BcDfG'


def test_r1_troca_caixa_unica_letra_consoante_minuscula():
    assert encode('z') == 'Z'


def test_r1_troca_caixa_unica_letra_consoante_maiuscula():
    assert encode('Z') == 'z'


# ---------------------------------------------------------------------------
# R1 - Substituição de vogais (+2 posições no alfabeto, após swapcase)
# ---------------------------------------------------------------------------

def test_r1_vogal_minuscula_a_vira_c():
    # 'a' -> swapcase 'A' -> 'C'
    assert encode('a') == 'C'


def test_r1_vogal_minuscula_e_vira_g():
    # 'e' -> swapcase 'E' -> 'G'
    assert encode('e') == 'G'


def test_r1_vogal_minuscula_i_vira_k():
    # 'i' -> swapcase 'I' -> 'K'
    assert encode('i') == 'K'


def test_r1_vogal_minuscula_o_vira_q():
    # 'o' -> swapcase 'O' -> 'Q'
    assert encode('o') == 'Q'


def test_r1_vogal_minuscula_u_vira_w():
    # 'u' -> swapcase 'U' -> 'W'
    assert encode('u') == 'W'


def test_r1_vogal_maiuscula_A_vira_c_minuscula():
    # 'A' -> swapcase 'a' -> 'c'
    assert encode('A') == 'c'


def test_r1_vogal_maiuscula_E_vira_g_minuscula():
    assert encode('E') == 'g'


def test_r1_vogal_maiuscula_I_vira_k_minuscula():
    assert encode('I') == 'k'


def test_r1_vogal_maiuscula_O_vira_q_minuscula():
    assert encode('O') == 'q'


def test_r1_vogal_maiuscula_U_vira_w_minuscula():
    assert encode('U') == 'w'


def test_r1_todas_vogais_minusculas():
    assert encode('aeiou') == 'CGKQW'


def test_r1_todas_vogais_maiusculas():
    assert encode('AEIOU') == 'cgkqw'


def test_r1_todas_vogais_mistas():
    assert encode('aEiOu') == 'CgKqW'


def test_r1_vogais_nao_sao_substituidas_pelo_mesmo_valor_da_consoante():
    # Consoante 'c' vira 'C' (apenas swapcase, sem deslocamento)
    assert encode('c') == 'C'
    # Vogal 'a' vira 'C' (swapcase + deslocamento)
    assert encode('a') == 'C'


# ---------------------------------------------------------------------------
# R1 - Caminho "else" do if (caracteres que não são vogais)
# ---------------------------------------------------------------------------

def test_r1_consoantes_nao_sao_substituidas_apenas_trocam_caixa():
    assert encode('bcdfghjklmnpqrstvwxyz') == 'BCDFGHJKLMNPQRSTVWXYZ'


def test_r1_consoantes_maiusculas_nao_sao_substituidas():
    assert encode('BCDFGHJKLMNPQRSTVWXYZ') == 'bcdfghjklmnpqrstvwxyz'


# ---------------------------------------------------------------------------
# R1 - Valores-limite do alfabeto para vogais (vizinhança de vogais)
# ---------------------------------------------------------------------------

def test_r1_limite_letra_antes_de_a_nao_e_vogal():
    # '`' não é letra; testamos 'b' (vizinha de 'a' no alfabeto, não é vogal)
    assert encode('b') == 'B'


def test_r1_limite_letra_depois_de_a_nao_e_vogal():
    assert encode('b') != encode('a')


def test_r1_limite_letra_depois_de_u_nao_e_vogal():
    # 'v' é a consoante logo após 'u'
    assert encode('v') == 'V'


def test_r1_limite_letra_antes_de_e_nao_e_vogal():
    # 'd' é a consoante logo após 'c', antes de 'e'
    assert encode('d') == 'D'


def test_r1_limite_letra_depois_de_o_nao_e_vogal():
    # 'p' é a consoante logo após 'o'
    assert encode('p') == 'P'


# ---------------------------------------------------------------------------
# R1 - Caminhos de entrada vazia / espaços / não-letras
# ---------------------------------------------------------------------------

def test_r1_mensagem_vazia_retorna_string_vazia():
    assert encode('') == ''


def test_r1_apenas_espacos_sao_preservados():
    assert encode('   ') == '   '


def test_r1_espacos_sao_preservados_entre_palavras():
    assert encode('a b') == 'C B'


def test_r1_caracteres_nao_letras_sao_preservados():
    # O código não faz nada além de swapcase e substituição de vogais,
    # então dígitos e pontuação permanecem inalterados.
    assert encode('1 2 3') == '1 2 3'
    assert encode('!?.') == '!?.'


def test_r1_digitos_e_vogais_misturados():
    assert encode('a1e2') == 'C1G2'


def test_r1_string_somente_com_pontuacao_e_espacos():
    assert encode(' . , ! ') == ' . , ! '


# ---------------------------------------------------------------------------
# R1 - Entradas com comprimento variado
# ---------------------------------------------------------------------------

def test_r1_palavra_unica_sem_vogais():
    assert encode('xyz') == 'XYZ'


def test_r1_palavra_unica_so_vogais():
    assert encode('aeiou') == 'CGKQW'


def test_r1_frase_longa_com_repeticao_de_vogais():
    assert encode('aaaa') == 'CCCC'


def test_r1_mensagem_longa():
    entrada = 'This is a message'
    assert encode(entrada * 3) == 'tHKS KS C MGSSCGG' * 3


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (tipos não-string)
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
    # bytes não possui swapcase() como str; o código atual falha
    with pytest.raises(AttributeError):
        encode(b'test')


# ---------------------------------------------------------------------------
# R1 - Caracteres Unicode fora do ASCII
# ---------------------------------------------------------------------------

def test_r1_caracteres_acentuados_nao_vogais_apenas_trocam_caixa():
    # 'á' não está em "aeiouAEIOU", então não é substituído, apenas swapcase
    assert encode('á') == 'Á'


def test_r1_caracteres_acentuados_maiusculos_apenas_trocam_caixa():
    assert encode('Á') == 'á'


def test_r1_letra_c_cedilha_apenas_troca_caixa():
    assert encode('ç') == 'Ç'
