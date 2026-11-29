import pytest

from alvo import encrypt


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
# ---------------------------------------------------------------------------

def test_r1_exemplo_hi_retorna_lm():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    assert encrypt('et') == 'ix'


# ---------------------------------------------------------------------------
# R1 — Deslocamento de 4 posições (2 * 2) no alfabeto, com rotação em 26
# ---------------------------------------------------------------------------

def test_r1_letra_a_desloca_para_e():
    # primeiro caractere do alfabeto, início do intervalo
    assert encrypt('a') == 'e'


def test_r1_letra_z_quebra_e_volta_para_d():
    # último caractere: o módulo 26 deve fazer a volta ao início
    assert encrypt('z') == 'd'


def test_r1_letra_w_limite_antes_da_volta():
    # w (índice 22) + 4 = 26 -> módulo gera 'a'
    assert encrypt('w') == 'a'


def test_r1_letra_v_ultima_sem_volta():
    # v (índice 21) + 4 = 25 -> 'z', ainda sem rotação
    assert encrypt('v') == 'z'


def test_r1_letra_x_primeira_com_volta():
    # x (índice 23) + 4 = 27 % 26 = 1 -> 'b'
    assert encrypt('x') == 'b'


def test_r1_alfabeto_completo_minusculo():
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


def test_r1_todas_letras_deslocadas_individualmente():
    esperado = {
        'a': 'e', 'b': 'f', 'c': 'g', 'd': 'h', 'e': 'i', 'f': 'j',
        'g': 'k', 'h': 'l', 'i': 'm', 'j': 'n', 'k': 'o', 'l': 'p',
        'm': 'q', 'n': 'r', 'o': 's', 'p': 't', 'q': 'u', 'r': 'v',
        's': 'w', 't': 'x', 'u': 'y', 'v': 'z', 'w': 'a', 'x': 'b',
        'y': 'c', 'z': 'd',
    }
    for entrada, saida in esperado.items():
        assert encrypt(entrada) == saida


# ---------------------------------------------------------------------------
# R1 — Caminho "if c in d" (verdadeiro): letras minúsculas são cifradas
# ---------------------------------------------------------------------------

def test_r1_palavra_com_letras_minusculas_cifra_todas():
    assert encrypt('abc') == 'efg'


def test_r1_string_longa_minuscula():
    assert encrypt('hello') == 'lipps'


# ---------------------------------------------------------------------------
# R1 — Caminho "else" (falso): caracteres fora de a-z são preservados
# ---------------------------------------------------------------------------

def test_r1_letra_maiuscula_nao_e_cifrada():
    # 'A' não está em d, deve ser copiado sem alteração
    assert encrypt('A') == 'A'


def test_r1_maiusculas_preservadas_em_mistura():
    assert encrypt('Ha') == 'Hе'.replace('е', 'e') or encrypt('Ha') == 'He'


def test_r1_digitos_preservados():
    assert encrypt('123') == '123'


def test_r1_espaco_preservado():
    assert encrypt('a b') == 'e f'


def test_r1_pontuacao_preservada():
    assert encrypt('a!') == 'e!'


def test_r1_caracteres_especiais_preservados():
    assert encrypt('@#$%') == '@#$%'


def test_r1_caractere_nao_ascii_preservado():
    assert encrypt('á') == 'á'


# ---------------------------------------------------------------------------
# R1 — Casos de borda: entrada vazia e laço sobre a string
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert encrypt('') == ''


def test_r1_um_unico_caractere_nao_letra_retorna_igual():
    assert encrypt(' ') == ' '


def test_r1_mistura_letras_e_nao_letras_na_ordem():
    assert encrypt('a1b2c3') == 'e1f2g3'


def test_r1_preserva_ordem_dos_caracteres():
    assert encrypt('zaz') == 'ded'


def test_r1_repeticao_do_mesmo_caractere():
    assert encrypt('aaaa') == 'eeee'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: tipos que não são str
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(123)


