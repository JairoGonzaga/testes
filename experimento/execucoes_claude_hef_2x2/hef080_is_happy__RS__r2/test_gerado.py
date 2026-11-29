import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 — Uma string é "happy" se tiver comprimento >= 3 e cada 3 letras
#      consecutivas forem distintas.
# ---------------------------------------------------------------------------

# Caminho: len(s) < 3 -> retorna False (cobre o if inicial)

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_um_caractere_retorna_false():
    assert is_happy("a") is False


def test_r1_dois_caracteres_distintos_retorna_false():
    # Limite inferior: len == 2, mesmo sem repetição, não atinge 3
    assert is_happy("ab") is False


def test_r1_dois_caracteres_iguais_retorna_false():
    assert is_happy("aa") is False


# Limite exato len == 3 (fronteira entre o if e o laço)

def test_r1_tres_caracteres_distintos_retorna_true():
    # Menor entrada que pode ser happy: len == 3, todos distintos
    assert is_happy("adb") is True


def test_r1_tres_caracteres_com_primeiro_e_segundo_iguais_retorna_false():
    # Testa s[i] == s[i+1]
    assert is_happy("aab") is False


def test_r1_tres_caracteres_com_segundo_e_terceiro_iguais_retorna_false():
    # Testa s[i+1] == s[i+2]
    assert is_happy("xyy") is False


def test_r1_tres_caracteres_com_primeiro_e_terceiro_iguais_retorna_false():
    # Testa s[i] == s[i+2] (única condição que só o terceiro operando captura)
    assert is_happy("aba") is False


def test_r1_tres_caracteres_todos_iguais_retorna_false():
    assert is_happy("aaa") is False


# ---------------------------------------------------------------------------
# R2 — Para cada janela deslizante de 3 caracteres, todos devem ser distintos.
#      A violação em QUALQUER janela torna a string não-happy.
# ---------------------------------------------------------------------------

def test_r2_primeira_janela_com_repeticao_retorna_false():
    # Violação na primeira janela (i = 0), string mais longa que 3
    assert is_happy("aabc") is False


def test_r2_ultima_janela_com_repeticao_retorna_false():
    # Violação apenas na última janela (i = len-3)
    assert is_happy("abca" + "a") is False  # "abcaa": janela "caa" viola


def test_r2_violacao_no_meio_retorna_false():
    # Janelas: "abc" ok, "bcb" viola (s[i] == s[i+2]), "cbd" ok
    assert is_happy("abcbd") is False


def test_r2_todas_janelas_validas_retorna_true():
    # Todas as janelas de 3 são distintas: abc, bca, cab, abc
    assert is_happy("abcabc") is True


def test_r2_quatro_caracteres_distintos_retorna_true():
    # Exemplo da especificação
    assert is_happy("abcd") is True


def test_r2_quatro_caracteres_com_par_repetido_retorna_false():
    # Exemplo da especificação: "aabb" viola na primeira janela
    assert is_happy("aabb") is False


def test_r2_repeticao_nao_adjacente_em_janela_de_tres_retorna_false():
    # Mesma letra a distância 2 dentro da mesma janela (s[i] == s[i+2])
    assert is_happy("abac") is False


def test_r2_repeticao_separada_por_mais_de_duas_posicoes_retorna_true():
    # Letra repetida, mas nunca dentro da mesma janela de 3
    # janelas: "abc", "bcd", "cda", "dab", "abe" -> nenhuma tem repetição
    assert is_happy("abcdabe") is True


def test_r2_string_longa_sem_violacao_retorna_true():
    s = "abcdefghij"
    assert is_happy(s) is True


def test_r2_string_longa_com_violacao_no_fim_retorna_false():
    s = "abcdefghijj"  # "ijj" viola na última janela
    assert is_happy(s) is False


def test_r2_string_longa_com_violacao_no_inicio_retorna_false():
    s = "aabcdefghij"  # "aab" viola na primeira janela
    assert is_happy(s) is False


# ---------------------------------------------------------------------------
# R3 — Caracteres não alfabéticos e maiúsculas são tratados como caracteres
#      comuns (comparação literal, sem normalização).
# ---------------------------------------------------------------------------

def test_r3_maiuscula_diferente_de_minuscula_retorna_true():
    # 'a' != 'A' na comparação literal
    assert is_happy("aAb") is True


def test_r3_maiusculas_iguais_retorna_false():
    assert is_happy("AAB") is False


def test_r3_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r3_digitos_com_repeticao_retorna_false():
    assert is_happy("112") is False


def test_r3_espacos_tratados_como_caracteres_retorna_false():
    # Dois espaços consecutivos formam repetição
    assert is_happy("a  b") is False


def test_r3_espacos_distintos_retorna_true():
    assert is_happy("a b") is True


def test_r3_caracteres_unicode_distintos_retorna_true():
    assert is_happy("áéí") is True


def test_r3_caracteres_unicode_repetidos_retorna_false():
    assert is_happy("áéá") is False
