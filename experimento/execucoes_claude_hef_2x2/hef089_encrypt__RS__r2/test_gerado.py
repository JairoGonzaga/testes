import pytest
from alvo import encrypt


# R1 — Rotação do alfabeto: cada letra avança 4 posições (2*2), módulo 26.

# --- Exemplos da docstring (valores fixados do comportamento atual) ---

def test_r1_exemplo_hi():
    assert encrypt('hi') == 'lm'


def test_r1_exemplo_asdfghjkl():
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_r1_exemplo_gf():
    assert encrypt('gf') == 'kj'


def test_r1_exemplo_et():
    assert encrypt('et') == 'ix'


# --- Caminho "if c in d" verdadeiro: letras minúsculas ---

def test_r1_primeira_letra_a_vira_e():
    assert encrypt('a') == 'e'


def test_r1_letra_b_vira_f():
    assert encrypt('b') == 'f'


def test_r1_letra_w_vira_a_wrap_around():
    # 'w' (índice 22) + 4 = 26 -> módulo 26 = 0 -> 'a'
    assert encrypt('w') == 'a'


def test_r1_letra_x_vira_b_wrap_around():
    assert encrypt('x') == 'b'


def test_r1_letra_y_vira_c_wrap_around():
    assert encrypt('y') == 'c'


def test_r1_letra_z_vira_d_limite_superior():
    # limite superior do alfabeto: índice 25 + 4 = 29 -> 3 -> 'd'
    assert encrypt('z') == 'd'


def test_r1_letra_v_vira_z_limite_antes_do_wrap():
    # índice 21 + 4 = 25 -> 'z' (último valor sem wrap)
    assert encrypt('v') == 'z'


def test_r1_alfabeto_minusculo_completo():
    assert encrypt('abcdefghijklmnopqrstuvwxyz') == 'efghijklmnopqrstuvwxyzabcd'


# --- Caminho "else": caracteres fora de 'a'..'z' são preservados ---

def test_r1_string_vazia_retorna_vazia():
    assert encrypt('') == ''


def test_r1_espaco_preservado():
    assert encrypt(' ') == ' '


def test_r1_letra_maiuscula_preservada_sem_cifrar():
    # 'A' não está em d, portanto é copiado sem alteração
    assert encrypt('A') == 'A'


def test_r1_maiusculas_preservadas_misturadas():
    assert encrypt('Hi') == 'Hm'


def test_r1_digitos_preservados():
    assert encrypt('0123456789') == '0123456789'


def test_r1_pontuacao_preservada():
    assert encrypt('!?.,;:') == '!?.,;:'


def test_r1_caracteres_mistos_com_espacos_e_pontuacao():
    assert encrypt('hi there!') == 'lm xlvih!'


def test_r1_caractere_acentuado_preservado():
    assert encrypt('é') == 'é'


def test_r1_caractere_unicode_fora_do_alfabeto_preservado():
    assert encrypt('ß') == 'ß'


def test_r1_quebra_de_linha_preservada():
    assert encrypt('a\nb') == 'e\nf'


def test_r1_tab_preservado():
    assert encrypt('a\tb') == 'e\tf'


# --- Laço: sequência de comportamentos ao longo da string ---

def test_r1_string_de_um_caractere_nao_cifrado():
    assert encrypt('1') == '1'


def test_r1_mesma_letra_repetida():
    assert encrypt('aaa') == 'eee'


def test_r1_letras_repetidas_com_wrap():
    assert encrypt('zzz') == 'ddd'


def test_r1_ordem_dos_caracteres_preservada():
    assert encrypt('abc') == 'efg'
    assert encrypt('cba') == 'gfe'


def test_r1_string_longa_mista():
    entrada = 'the quick brown fox 123!'
    esperado = 'xli umygc fsvqi jsb 123!'
    assert encrypt(entrada) == esperado


def test_r1_resultado_mesmo_tamanho_da_entrada():
    entrada = 'Hello, World! 42'
    assert len(encrypt(entrada)) == len(entrada)


# --- Entradas inválidas: tipos não-string ---
# O código itera sobre `s` e chama `c in d`; com None, a iteração levanta TypeError.

def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        encrypt(None)


def test_r1_entrada_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        encrypt(123)


def test_r1_entrada_float_levanta_typeerror():
    with pytest.raises(TypeError):
        encrypt(1.5)
