import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 - Regra: string é "happy" se len >= 3 e todas as janelas de 3 letras
# consecutivas tiverem caracteres distintos (s[i], s[i+1], s[i+2] distintos).
# ---------------------------------------------------------------------------


# Caminho: len(s) < 3 -> return False (limite inferior: 0, 1, 2 e 3)

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_comprimento_1_retorna_false():
    assert is_happy("a") is False


def test_r1_comprimento_2_retorna_false():
    assert is_happy("aa") is False


def test_r1_comprimento_2_distintos_retorna_false():
    # Limite: len == 2 com caracteres distintos ainda retorna False (len < 3)
    assert is_happy("ab") is False


def test_r1_comprimento_3_distintos_retorna_true():
    # Limite: len == 3 é o menor comprimento que pode ser happy
    assert is_happy("adb") is True


# Caminho: len >= 3 e a janela contém repetição -> return False
# Cada uma das três comparações do if (s[i]==s[i+1], s[i+1]==s[i+2], s[i]==s[i+2])


def test_r1_comprimento_3_primeiro_par_igual_retorna_false():
    # s[i] == s[i+1]
    assert is_happy("aab") is False


def test_r1_comprimento_3_segundo_par_igual_retorna_false():
    # s[i+1] == s[i+2]
    assert is_happy("xyy") is False


def test_r1_comprimento_3_extremos_iguais_retorna_false():
    # s[i] == s[i+2] (só o terceiro par é igual)
    assert is_happy("aba") is False


def test_r1_comprimento_3_todos_iguais_retorna_false():
    assert is_happy("aaa") is False


# Caminho: laço percorre todas as janelas e retorna True quando nenhuma falha


def test_r1_comprimento_4_distintos_retorna_true():
    assert is_happy("abcd") is True


def test_r1_comprimento_4_com_repeticao_em_janela_final_retorna_false():
    # Primeira janela "abc" ok; segunda "bcc" falha -> detecta falha no fim do laço
    assert is_happy("abcc") is False


def test_r1_comprimento_4_com_repeticao_em_janela_inicial_retorna_false():
    # Primeira janela "aab" falha logo no início
    assert is_happy("aabc") is False


def test_r1_comprimento_4_repeticao_nao_consecutiva_na_janela_retorna_false():
    # "aba" em s[0:3] -> s[i] == s[i+2]; "bac" ok; mas a janela 0 já falha
    assert is_happy("abac") is False


def test_r1_comprimento_5_distintos_em_janelas_retorna_true():
    assert is_happy("abcde") is True


def test_r1_comprimento_longo_sem_repeticao_em_janela_retorna_true():
    # Padrão repetido com período 3 não tem janelas com caracteres repetidos
    assert is_happy("abcabcabc") is True


def test_r1_comprimento_longo_com_repeticao_no_meio_retorna_false():
    assert is_happy("abcdefgfhij") is False


# Exemplos da docstring (fixam o comportamento documentado)

def test_r1_exemplo_docstring_a_retorna_false():
    assert is_happy("a") is False


def test_r1_exemplo_docstring_aa_retorna_false():
    assert is_happy("aa") is False


def test_r1_exemplo_docstring_abcd_retorna_true():
    assert is_happy("abcd") is True


def test_r1_exemplo_docstring_aabb_retorna_false():
    assert is_happy("aabb") is False


def test_r1_exemplo_docstring_adb_retorna_true():
    assert is_happy("adb") is True


def test_r1_exemplo_docstring_xyy_retorna_false():
    assert is_happy("xyy") is False


# Entradas com caracteres não alfabéticos (o código trata qualquer caractere)

def test_r1_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r1_digitos_com_repeticao_retorna_false():
    assert is_happy("1223") is False


def test_r1_espacos_e_simbolos_distintos_retorna_true():
    assert is_happy("a b") is True


def test_r1_caracteres_unicode_distintos_retorna_true():
    assert is_happy("áéí") is True


def test_r1_caracteres_unicode_repetidos_retorna_false():
    assert is_happy("áá é") is False


# Diferença de maiúsculas/minúsculas é tratada como caracteres distintos

def test_r1_maiusculas_minusculas_sao_distintas_retorna_true():
    assert is_happy("aAb") is True


def test_r1_maiusculas_minusculas_iguais_retorna_false():
    assert is_happy("aAa") is False


# Entradas inválidas: o código não valida tipo; None levanta TypeError em len()

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_happy(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_happy(123)
