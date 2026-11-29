import pytest
from alvo import encrypt


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento de referência)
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
# R1 — Deslocamento de 4 posições (2*2) com rotação do alfabeto (mod 26)
# ---------------------------------------------------------------------------

def test_r1_primeira_letra_a_desloca_para_e():
    assert encrypt('a') == 'e'


def test_r1_letra_z_da_volta_no_alfabeto():
    # z (índice 25) + 4 = 29 -> mod 26 = 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_letra_w_limite_antes_do_wraparound():
    # w (índice 22) + 4 = 26 -> mod 26 = 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_letra_v_ultima_sem_wraparound():
    # v (índice 21) + 4 = 25 -> 'z'
    assert encrypt('v') == 'z'


def test_r1_alfabeto_completo_minusculo():
    entrada = 'abcdefghijklmnopqrstuvwxyz'
    esperado = 'efghijklmnopqrstuvwxyzabcd'
    assert encrypt(entrada) == esperado


def test_r1_cada_letra_desloca_quatro_posicoes():
    d = 'abcdefghijklmnopqrstuvwxyz'
    for i, c in enumerate(d):
        assert encrypt(c) == d[(i + 4) % 26]


# ---------------------------------------------------------------------------
# R1 — Caminho "c in d" falso: caracteres não minúsculos são preservados
# ---------------------------------------------------------------------------

def test_r1_maiusculas_sao_preservadas():
    assert encrypt('ABC') == 'ABC'


def test_r1_digitos_sao_preservados():
    assert encrypt('12345') == '12345'


def test_r1_espacos_sao_preservados():
    assert encrypt('a b') == 'e f'


def test_r1_pontuacao_e_preservada():
    assert encrypt('a!b?c.') == 'e!f?g.'


def test_r1_caracteres_acentuados_sao_preservados():
    assert encrypt('á') == 'á'
    assert encrypt('ç') == 'ç'


def test_r1_caractere_unicode_fora_do_alfabeto_e_preservado():
    assert encrypt('€') == '€'


def test_r1_quebra_de_linha_e_tab_sao_preservados():
    assert encrypt('a\nb\tc') == 'e\nf\tg'


# ---------------------------------------------------------------------------
# R1 — Entradas de contorno do laço
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_vazia():
    assert encrypt('') == ''


def test_r1_string_somente_com_caracteres_fora_do_alfabeto():
    assert encrypt('123 !?') == '123 !?'


def test_r1_string_com_mistura_de_validos_e_invalidos():
    assert encrypt('a1z ') == 'e1d '


def test_r1_repeticao_de_mesma_letra():
    assert encrypt('aaaa') == 'eeee'


def test_r1_preserva_comprimento_da_entrada():
    entrada = 'Hello, World! 123 xyz'
    assert len(encrypt(entrada)) == len(entrada)


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada inválidos (comportamento atual: erro)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        encrypt(123)


