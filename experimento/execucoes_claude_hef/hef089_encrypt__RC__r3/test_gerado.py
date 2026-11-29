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
# R1 — Deslocamento de 4 posições (2*2) no alfabeto, com dobra de 26
# ---------------------------------------------------------------------------

def test_r1_primeira_letra_a_vira_e():
    assert encrypt('a') == 'e'


def test_r1_letra_z_da_volta_para_d():
    # z (índice 25) + 4 = 29 -> 29 % 26 = 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_letra_w_limite_inferior_da_dobra():
    # w (índice 22) + 4 = 26 -> 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_letra_v_antes_da_dobra():
    # v (índice 21) + 4 = 25 -> 'z'
    assert encrypt('v') == 'z'


def test_r1_letra_x_depois_da_dobra():
    # x (índice 23) + 4 = 27 -> 1 -> 'b'
    assert encrypt('x') == 'b'


def test_r1_letra_y_depois_da_dobra():
    # y (índice 24) + 4 = 28 -> 2 -> 'c'
    assert encrypt('y') == 'c'


def test_r1_letra_s_limite_superior_sem_dobra():
    # s (índice 18) + 4 = 22 -> 'w'
    assert encrypt('s') == 'w'


def test_r1_letra_t_limite_com_dobra_minima():
    # t (índice 19) + 4 = 23 -> 'x'
    assert encrypt('t') == 'x'


def test_r1_todas_as_letras_minusculas_mapeadas():
    alfabeto = 'abcdefghijklmnopqrstuvwxyz'
    esperado = ''.join(alfabeto[(i + 4) % 26] for i in range(26))
    assert encrypt(alfabeto) == esperado


def test_r1_resultado_completo_alfabeto():
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


# ---------------------------------------------------------------------------
# R1 — Caminho do "if c in d" falso: caracteres fora de a-z são preservados
# ---------------------------------------------------------------------------

def test_r1_maiusculas_sao_preservadas():
    assert encrypt('ABC') == 'ABC'


def test_r1_digitos_sao_preservados():
    assert encrypt('12345') == '12345'


def test_r1_espacos_sao_preservados():
    assert encrypt('a b') == 'e f'


def test_r1_pontuacao_e_preservada():
    assert encrypt('a!b?c.') == 'e!f?g.'


def test_r1_caractere_nao_ascii_preservado():
    assert encrypt('é') == 'é'




def test_r1_mistura_minusculas_e_maiusculas():
    # 'a' -> 'e', 'B' preservado, 'c' -> 'g'
    assert encrypt('aBc') == 'eBg'


# ---------------------------------------------------------------------------
# R1 — Entradas de tamanho limite (laço for: zero, uma e muitas iterações)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert encrypt('') == ''


def test_r1_um_unico_caractere_nao_alfabetico():
    assert encrypt('?') == '?'


def test_r1_um_unico_caractere_alfabetico():
    assert encrypt('m') == 'q'


def test_r1_string_longa_repetida():
    entrada = 'hi' * 1000
    assert encrypt(entrada) == 'lm' * 1000


def test_r1_string_longa_com_espacos():
    entrada = ' '.join(['hi'] * 500)
    assert encrypt(entrada) == ' '.join(['lm'] * 500)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / tipos não string (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(123)




def test_r1_bytes_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(b'hi')
