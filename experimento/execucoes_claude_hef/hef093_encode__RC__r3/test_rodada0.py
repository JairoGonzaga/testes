import pytest
from alvo import encode


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_test():
    assert encode('test') == 'TGST'


def test_r1_exemplo_docstring_this_is_a_message():
    assert encode('This is a message') == 'tHKS KS C MGSSCGG'


# ---------------------------------------------------------------------------
# R1 — Inversão de caixa (swapcase) em todas as letras
# ---------------------------------------------------------------------------

def test_r1_swapcase_apenas_consoantes_minusculas():
    assert encode('bcdfg') == 'BCDFG'


def test_r1_swapcase_apenas_consoantes_maiusculas():
    assert encode('BCDFG') == 'bcdfg'


def test_r1_swapcase_mistura_consoantes():
    assert encode('bCdFg') == 'BcDfG'


def test_r1_swapcase_vogais_minusculas_sao_substituidas_e_maiusculas():
    # 'a' -> 'A' -> 'C'; 'e' -> 'E' -> 'G'; 'i' -> 'I' -> 'K'; 'o' -> 'O' -> 'Q'; 'u' -> 'U' -> 'W'
    assert encode('aeiou') == 'CGKQW'


def test_r1_swapcase_vogais_maiusculas_sao_substituidas_e_minusculas():
    # 'A' -> 'a' -> 'c'; 'E' -> 'e' -> 'g'; 'I' -> 'i' -> 'k'; 'O' -> 'o' -> 'q'; 'U' -> 'u' -> 'w'
    assert encode('AEIOU') == 'cgkqw'


# ---------------------------------------------------------------------------
# R1 — Substituição de vogais (+2 posições no alfabeto, após swapcase)
# ---------------------------------------------------------------------------

def test_r1_vogal_a_vira_c_apos_swapcase():
    # 'a' -> 'A' (swapcase) -> 'C'
    assert encode('a') == 'C'


def test_r1_vogal_e_vira_g_apos_swapcase():
    assert encode('e') == 'G'


def test_r1_vogal_i_vira_k_apos_swapcase():
    assert encode('i') == 'K'


def test_r1_vogal_o_vira_q_apos_swapcase():
    assert encode('o') == 'Q'


def test_r1_vogal_u_vira_w_apos_swapcase():
    assert encode('u') == 'W'


def test_r1_vogal_maiuscula_a_vira_c_minusculo():
    # 'A' -> 'a' (swapcase) -> 'c'
    assert encode('A') == 'c'


def test_r1_vogal_maiuscula_e_vira_g_minusculo():
    assert encode('E') == 'g'


def test_r1_vogal_maiuscula_i_vira_k_minusculo():
    assert encode('I') == 'k'


def test_r1_vogal_maiuscula_o_vira_q_minusculo():
    assert encode('O') == 'q'


def test_r1_vogal_maiuscula_u_vira_w_minusculo():
    assert encode('U') == 'w'


def test_r1_consoante_nao_e_substituida_apenas_troca_caixa():
    assert encode('b') == 'B'
    assert encode('B') == 'b'


def test_r1_consoantes_proximas_as_vogais_nao_sao_substituidas():
    # 'y' é consoante aqui; 'z' também; apenas swapcase
    assert encode('yz') == 'YZ'
    assert encode('YZ') == 'yz'


# ---------------------------------------------------------------------------
# R1 — Espaços, pontuação e demais caracteres não-letra (swapcase não altera)
# ---------------------------------------------------------------------------

def test_r1_espaco_preservado():
    assert encode(' ') == ' '


def test_r1_multiplos_espacos_preservados():
    assert encode('a  b') == 'C  B'


def test_r1_digitos_preservados():
    assert encode('123') == '123'


def test_r1_pontuacao_preservada():
    assert encode('.,!?') == '.,!?'


def test_r1_mistura_letras_digitos_e_pontuacao():
    assert encode('a1b2!') == 'C1B2!'


def test_r1_quebra_de_linha_e_tab_preservados():
    assert encode('a\nb\tc') == 'C\nB\tC'


# ---------------------------------------------------------------------------
# R1 — Valores-limite do alfabeto (vogais e vizinhança)
# ---------------------------------------------------------------------------

def test_r1_limite_letra_imediatamente_antes_de_vogal_nao_substituida():
    # 'd' é o vizinho de 'c'; 'z' é o último do alfabeto
    assert encode('d') == 'D'
    assert encode('z') == 'Z'


def test_r1_limite_letra_imediatamente_depois_de_vogal_nao_substituida():
    # 'b' e 'f' são vizinhos das vogais 'a' e 'e' respectivamente
    assert encode('f') == 'F'
    assert encode('j') == 'J'


def test_r1_vogais_nao_sao_substituidas_mais_de_uma_vez():
    # 'a' -> 'C'. 'C' é consoante, não deve ser alterado novamente.
    assert encode('aa') == 'CC'


def test_r1_vogal_substituida_nao_recebe_nova_substituicao():
    # 'u' -> 'W' (não 'Y'), 'o' -> 'Q' (não 'S')
    assert encode('uo') == 'WQ'


# ---------------------------------------------------------------------------
# R1 — Entradas de borda (vazia, unitária, só vogais, só consoantes)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_vazia():
    assert encode('') == ''


def test_r1_entrada_de_um_unico_caractere_consoante():
    assert encode('x') == 'X'


def test_r1_entrada_de_um_unico_caractere_vogal():
    assert encode('e') == 'G'




def test_r1_somente_consoantes_mistas_caixa():
    assert encode('bCdFg') == 'BcDfG'


def test_r1_palavra_com_todas_as_vogais_e_consoantes():
    assert encode('Hello World') == 'hGLLQ wQRLD'


def test_r1_palavra_longa_repetida_mantem_comportamento():
    assert encode('test' * 3) == 'TGSTTGSTTGST'


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: tipos não-str)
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
