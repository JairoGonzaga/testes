import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos


# Exemplos da docstring
def test_r1_string_vazia_retorna_zero():
    assert digitSum("") == 0


def test_r1_abAB_soma_apenas_maiusculas():
    # A(65) + B(66) = 131
    assert digitSum("abAB") == 131


def test_r1_abcCd_soma_apenas_maiusculas():
    # C(67) = 67
    assert digitSum("abcCd") == 67


def test_r1_helloE_soma_apenas_maiusculas():
    # E(69) = 69
    assert digitSum("helloE") == 69


def test_r1_woArBld_soma_apenas_maiusculas():
    # A(65) + B(66) = 131
    assert digitSum("woArBld") == 131


def test_r1_aAaaaXa_soma_apenas_maiusculas():
    # A(65) + X(88) = 153
    assert digitSum("aAaaaXa") == 153


# Caminho do if s == "" (ramo verdadeiro e falso)
def test_r1_if_string_vazia_ramo_verdadeiro_retorna_zero():
    assert digitSum("") == 0


def test_r1_if_string_nao_vazia_ramo_falso_executa_soma():
    assert digitSum("A") == 65


# Laço e expressão geradora: caracteres não maiúsculos contribuem 0
def test_r1_somente_minusculas_retorna_zero():
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_digitos_retorna_zero():
    assert digitSum("0123456789") == 0


def test_r1_somente_espacos_e_pontuacao_retorna_zero():
    assert digitSum(" !?,.;:") == 0


def test_r1_um_unico_caractere_minusculo_retorna_zero():
    assert digitSum("a") == 0


def test_r1_um_unico_caractere_maiusculo():
    assert digitSum("Z") == 90


# Valores-limite do intervalo de maiúsculas ASCII (A=65, Z=90)
def test_r1_limite_inferior_A_maiusculo():
    assert digitSum("A") == 65


def test_r1_limite_superior_Z_maiusculo():
    assert digitSum("Z") == 90


def test_r1_logo_abaixo_do_limite_inferior_@_nao_soma():
    # '@' tem ord 64, não é maiúsculo
    assert digitSum("@") == 0


def test_r1_logo_acima_do_limite_superior_bracket_nao_soma():
    # '[' tem ord 91, não é maiúsculo
    assert digitSum("[") == 0


def test_r1_logo_abaixo_de_a_minuscula_nao_soma():
    # '`' tem ord 96, não é maiúsculo
    assert digitSum("`") == 0


def test_r1_a_minuscula_nao_soma():
    # 'a' tem ord 97
    assert digitSum("a") == 0


def test_r1_intervalo_completo_de_maiusculas():
    # soma de 65 a 90
    assert digitSum("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == sum(range(65, 91))


def test_r1_maiusculas_repetidas_acumulam():
    assert digitSum("AAA") == 195


def test_r1_maiusculas_intercaladas_com_minusculas():
    assert digitSum("aAbBcC") == 65 + 66 + 67


def test_r1_ordem_dos_caracteres_nao_altera_soma():
    assert digitSum("ZA") == digitSum("AZ") == 155


# Caracteres não-ASCII: isupper() True para maiúsculas Unicode, ord ultrapassa 127
def test_r1_maiuscula_latina_acentuada_soma_codigo_unicode():
    # 'É' tem ord 201 e isupper() é True
    assert digitSum("É") == 201


def test_r1_maiuscula_grega_soma_codigo_unicode():
    # 'Ω' (U+03A9) tem ord 937
    assert digitSum("Ω") == 937


def test_r1_minuscula_acentuada_nao_soma():
    assert digitSum("é") == 0


# Entradas inválidas: o código não as trata explicitamente
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_entrada_lista_de_strings_levanta_attribute_error():
    # 'isupper' é chamado sobre o elemento da lista, que é str; a lista em si
    # faz 'char' ser uma string inteira, cujo isupper() é False -> soma 0
    assert digitSum(["A", "B"]) == 0
