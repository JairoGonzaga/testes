import pytest
from alvo import is_happy


# R1 — A string é "happy" se o comprimento for pelo menos 3 e
# cada 3 letras consecutivas forem distintas.


# Exemplos da docstring

def test_r1_exemplo_a_retorna_false():
    assert is_happy("a") is False


def test_r1_exemplo_aa_retorna_false():
    assert is_happy("aa") is False


def test_r1_exemplo_abcd_retorna_true():
    assert is_happy("abcd") is True


def test_r1_exemplo_aabb_retorna_false():
    assert is_happy("aabb") is False


def test_r1_exemplo_adb_retorna_true():
    assert is_happy("adb") is True


def test_r1_exemplo_xyy_retorna_false():
    assert is_happy("xyy") is False


# Valores-limite de comprimento (R1: comprimento mínimo 3)

def test_r1_limite_comprimento_vazio_retorna_false():
    assert is_happy("") is False


def test_r1_limite_comprimento_1_retorna_false():
    assert is_happy("x") is False


def test_r1_limite_comprimento_2_distintos_retorna_false():
    assert is_happy("ab") is False


def test_r1_limite_comprimento_3_distintos_retorna_true():
    assert is_happy("abc") is True


def test_r1_limite_comprimento_3_repetidos_retorna_false():
    assert is_happy("aaa") is False


def test_r1_limite_comprimento_3_com_dois_iguais_retorna_false():
    assert is_happy("aba") is False


# Cada janela de 3 letras consecutivas deve ter letras distintas

def test_r1_janela_inicial_repetida_retorna_false():
    assert is_happy("aabc") is False


def test_r1_janela_final_repetida_retorna_false():
    assert is_happy("abcc") is False


def test_r1_janela_central_repetida_retorna_false():
    assert is_happy("abbc") is False


def test_r1_repeticao_nao_consecutiva_em_janela_valida_retorna_true():
    # 'a' se repete a distância 3, mas nenhuma janela de 3 tem letras repetidas
    assert is_happy("abca") is True


def test_r1_todas_janelas_distintas_em_string_longa_retorna_true():
    assert is_happy("abcdabcd") is True


def test_r1_uma_janela_invalida_no_meio_de_string_longa_retorna_false():
    assert is_happy("abcdbcdx") is False  # janela 'bcd'? válida; 'cdb'? válida; ver abaixo
