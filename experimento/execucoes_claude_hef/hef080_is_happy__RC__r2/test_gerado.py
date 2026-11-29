import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 — Uma string é "happy" se o comprimento for >= 3 e cada três letras
# consecutivas forem distintas (s[i], s[i+1], s[i+2] todas diferentes).
# ---------------------------------------------------------------------------

# Caminho: len(s) < 3 -> False (valores-limite: 0, 1, 2)

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_comprimento_1_retorna_false():
    assert is_happy("a") is False


def test_r1_comprimento_2_iguais_retorna_false():
    assert is_happy("aa") is False


def test_r1_comprimento_2_distintos_retorna_false():
    # Comprimento 2 é inferior ao mínimo, mesmo com caracteres diferentes
    assert is_happy("ab") is False


# Limite inferior do comprimento: exatamente 3

def test_r1_comprimento_3_distintos_retorna_true():
    assert is_happy("adb") is True


def test_r1_comprimento_3_com_dois_iguais_inicio_retorna_false():
    # Ramo s[i] == s[i+1]
    assert is_happy("xyy") is False


def test_r1_comprimento_3_com_dois_iguais_fim_retorna_false():
    # Ramo s[i+1] == s[i+2]
    assert is_happy("yyx") is False


def test_r1_comprimento_3_com_primeiro_e_ultimo_iguais_retorna_false():
    # Ramo s[i] == s[i+2] (com s[i] != s[i+1] e s[i+1] != s[i+2])
    assert is_happy("aba") is False


def test_r1_comprimento_3_todos_iguais_retorna_false():
    assert is_happy("aaa") is False


# Laço: verificação de janelas sucessivas

def test_r1_comprimento_4_distintos_retorna_true():
    # Duas janelas, ambas válidas
    assert is_happy("abcd") is True


def test_r1_comprimento_4_com_repeticao_em_par_retorna_false():
    # aabb: janela "aab" falha na primeira iteração
    assert is_happy("aabb") is False


def test_r1_falha_na_segunda_janela_retorna_false():
    # Primeira janela "abc" é válida; segunda "bcb" falha (s[i] == s[i+2])
    assert is_happy("abcb") is False


def test_r1_falha_apenas_na_ultima_janela_retorna_false():
    # Janelas: "abc", "bcd", "cda" válidas; "dab" válida; ajuste para falha na última:
    # "abcdd": janelas "abc","bcd","cdd" -> última falha (s[i+1] == s[i+2])
    assert is_happy("abcdd") is False


def test_r1_todas_janelas_validas_comprimento_longo_retorna_true():
    assert is_happy("abcdefgh") is True


def test_r1_padrao_ciclico_de_tres_retorna_true():
    # "abcabcabc": toda janela de 3 contém letras distintas
    assert is_happy("abcabcabc") is True


def test_r1_padrao_ciclico_com_quebra_no_meio_retorna_false():
    # "abcabbabc": janela "bba" quebra a regra
    assert is_happy("abcabbabc") is False


def test_r1_repeticao_distante_nao_invalida_retorna_true():
    # Caracteres iguais a mais de 2 posições de distância são permitidos
    assert is_happy("abcda") is True


def test_r1_ultimo_par_igual_longo_retorna_false():
    assert is_happy("abcdefgg") is False


def test_r1_primeiro_par_igual_longo_retorna_false():
    assert is_happy("aabcdefg") is False


# Entradas com caracteres não alfabéticos / maiúsculas (comparação literal)

def test_r1_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r1_digitos_com_repeticao_retorna_false():
    assert is_happy("121") is False


def test_r1_maiusculas_e_minusculas_sao_diferentes_retorna_true():
    # 'a' != 'A': comparação é sensível a caixa
    assert is_happy("aAb") is True


def test_r1_espacos_como_caracteres_retorna_false():
    # "a  " tem dois espaços consecutivos -> janela inválida
    assert is_happy("a  ") is False


def test_r1_espacos_distintos_retorna_true():
    assert is_happy("a b") is True
