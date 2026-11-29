import pytest
from alvo import encrypt


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_hi():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et():
    assert encrypt('et') == 'ix'


# ---------------------------------------------------------------------------
# R1 — Deslocamento de 4 posições (2*2) para letras minúsculas
# ---------------------------------------------------------------------------

def test_r1_deslocamento_a_para_e():
    assert encrypt('a') == 'e'


def test_r1_limite_inicio_do_alfabeto_b_para_f():
    assert encrypt('b') == 'f'


def test_r1_limite_w_para_a_wraparound():
    # 'w' (índice 22) + 4 = 26 % 26 = 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_limite_x_para_b_wraparound():
    # 'x' (índice 23) + 4 = 27 % 26 = 1 -> 'b'
    assert encrypt('x') == 'b'


def test_r1_limite_z_para_d_wraparound():
    # 'z' (índice 25) + 4 = 29 % 26 = 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_limite_v_para_z_sem_wraparound():
    # 'v' (índice 21) + 4 = 25 -> 'z'
    assert encrypt('v') == 'z'


def test_r1_todas_as_letras_minusculas():
    entrada = 'abcdefghijklmnopqrstuvwxyz'
    esperado = 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt(entrada) == esperado


# ---------------------------------------------------------------------------
# R1 — Caminho do "if c in d" falso: caracteres fora do alfabeto são mantidos
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_alfabetico_mantido():
    assert encrypt('1') == '1'


def test_r1_espaco_mantido():
    assert encrypt(' ') == ' '


def test_r1_pontuacao_mantida():
    assert encrypt('!?.,') == '!?.,'


def test_r1_mistura_letras_e_nao_letras():
    # 'a'->'e', ' ' mantido, 'b'->'f', '!' mantido
    assert encrypt('a b!') == 'e f!'


# ---------------------------------------------------------------------------
# R1 — Caracteres maiúsculos NÃO estão em 'd', portanto são mantidos sem cifra
# (comportamento atual, fixado por regressão)
# ---------------------------------------------------------------------------

def test_r1_maiuscula_nao_e_cifrada():
    assert encrypt('A') == 'A'


def test_r1_maiusculas_e_minusculas_misturadas():
    assert encrypt('Hi') == 'Hm'


def test_r1_todas_as_maiusculas_mantidas():
    entrada = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    assert encrypt(entrada) == entrada


# ---------------------------------------------------------------------------
# R1 — Entradas vazias e acúmulo do retorno
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert encrypt('') == ''


def test_r1_string_com_um_caractere_nao_alfabetico():
    assert encrypt('@') == '@'


def test_r1_palavra_com_repeticao_de_letras():
    assert encrypt('aaa') == 'eee'


def test_r1_comprimento_da_saida_igual_a_entrada():
    entrada = 'hello world 123!'
    assert len(encrypt(entrada)) == len(entrada)


def test_r1_cifra_preserva_caracteres_nao_letras_em_posicoes_corretas():
    assert encrypt('a1b2c3') == 'e1f2g3'


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código atual não valida tipo
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(123)
