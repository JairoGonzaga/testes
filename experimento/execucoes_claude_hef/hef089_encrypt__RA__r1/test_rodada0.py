import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra avança 4 posições (2*2), módulo 26.

# --- Exemplos da docstring (valores fixados) ---

def test_r1_exemplo_hi_retorna_lm():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl_retorna_ewhjklnop():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf_retorna_kj():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et_retorna_ix():
    assert encrypt('et') == 'ix'


# --- Valores-limite do alfabeto (início e fim, e wrap-around) ---

def test_r1_primeira_letra_a_vira_e():
    assert encrypt('a') == 'e'


def test_r1_ultima_letra_z_faz_wrap_para_d():
    # z (índice 25) + 4 = 29 % 26 = 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_limite_w_faz_wrap_para_a():
    # w (índice 22) + 4 = 26 % 26 = 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_limite_v_sem_wrap_para_z():
    # v (índice 21) + 4 = 25 -> 'z'
    assert encrypt('v') == 'z'


def test_r1_limite_x_com_wrap_para_b():
    # x (índice 23) + 4 = 27 % 26 = 1 -> 'b'
    assert encrypt('x') == 'b'


def test_r1_alfabeto_completo_minusculo():
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


# --- Caminho "if c in d" falso: caracteres fora de a-z são preservados ---

def test_r1_maiusculas_sao_preservadas():
    assert encrypt('ABC') == 'ABC'


def test_r1_digitos_sao_preservados():
    assert encrypt('123') == '123'


def test_r1_espacos_sao_preservados():
    assert encrypt('a b') == 'e f'


def test_r1_pontuacao_e_preservada():
    assert encrypt('a!b?') == 'e!f?'


def test_r1_caractere_acentuado_e_preservado():
    assert encrypt('é') == 'é'


def test_r1_mistura_maiuscula_minuscula_preserva_maiuscula():
    assert encrypt('aBc') == 'eBg'


# --- Entradas vazias e casos de borda ---

def test_r1_string_vazia_retorna_string_vazia():
    assert encrypt('') == ''


def test_r1_um_unico_caractere_nao_alfabetico():
    assert encrypt(' ') == ' '


def test_r1_string_somente_nao_alfabetica_preservada():
    assert encrypt('#$%') == '#$%'


def test_r1_resultado_preserva_comprimento():
    entrada = 'hello world, 123!'
    assert len(encrypt(entrada)) == len(entrada)


# --- Comportamento de tipo: entradas não-string ---

def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        encrypt(123)


def test_r1_entrada_lista_de_caracteres_retorna_lista_de_chars_cifrados():
    # Iterar sobre lista: cada item é comparado com 'in d' (substring).
    # 'a' está em d -> 'e'; 'b' está em d -> 'f'.
    assert encrypt(['a', 'b']) == 'ef'


# --- Idempotência parcial / composição (fixa comportamento de aritmética) ---

def test_r1_aplicar_26_vezes_cifra_quatro_vezes_com_mod():
    # 4 * 26 = 104 é múltiplo de 26; cada aplicação soma 4, então 26 aplicações = +104 = 0 mod 26.
    s = 'hello'
    resultado = s
    for _ in range(26):
        resultado = encrypt(resultado)
    assert resultado == s
