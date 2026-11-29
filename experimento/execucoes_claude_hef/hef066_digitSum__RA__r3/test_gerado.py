import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos

# Exemplos da docstring
def test_r1_string_vazia_retorna_zero():
    assert digitSum("") == 0


def test_r1_exemplo_abAB():
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd():
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE():
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld():
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa():
    assert digitSum("aAaaaXa") == 153


# Caminho do if s == "": (ramo verdadeiro e falso)
def test_r1_ramo_if_verdadeiro_string_vazia():
    assert digitSum("") == 0


def test_r1_ramo_if_falso_string_nao_vazia_sem_maiusculas():
    # Não entra no if; soma gerada pelo generator resulta em 0
    assert digitSum("abc") == 0


# Ramo do generator: char.isupper() verdadeiro e falso
def test_r1_somente_maiusculas():
    assert digitSum("ABC") == ord("A") + ord("B") + ord("C")


def test_r1_somente_minusculas_retorna_zero():
    assert digitSum("abcxyz") == 0


def test_r1_mistura_maiusculas_e_minusculas():
    assert digitSum("aBcD") == ord("B") + ord("D")


# Valores-limite de isupper: letras maiúsculas e minúsculas nas bordas da tabela ASCII
def test_r1_limite_inferior_maiusculas_A():
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculas_Z():
    assert digitSum("Z") == 90


def test_r1_limite_inferior_minusculas_a_nao_soma():
    assert digitSum("a") == 0


def test_r1_limite_superior_minusculas_z_nao_soma():
    assert digitSum("z") == 0


def test_r1_caracteres_logo_antes_de_A_nao_somam():
    # '@' tem código 64, imediatamente antes de 'A'
    assert digitSum("@") == 0


def test_r1_caracteres_logo_depois_de_Z_nao_somam():
    # '[' tem código 91, imediatamente depois de 'Z'
    assert digitSum("[") == 0


def test_r1_caracteres_logo_antes_de_a_nao_somam():
    # '`' tem código 96, imediatamente antes de 'a'
    assert digitSum("`") == 0


def test_r1_caracteres_logo_depois_de_z_nao_somam():
    # '{' tem código 123, imediatamente depois de 'z'
    assert digitSum("{") == 0


# Dígitos, espaços e pontuação não são maiúsculos
def test_r1_digitos_nao_somam():
    assert digitSum("0123456789") == 0


def test_r1_espacos_nao_somam():
    assert digitSum("   ") == 0


def test_r1_pontuacao_nao_soma():
    assert digitSum("!@#$%^&*()") == 0


# Caracteres com acento maiúsculo (Unicode): isupper() é True, ord() segue o código Unicode
def test_r1_maiusculo_acentuado_unicode_soma_codigo_unicode():
    assert digitSum("É") == ord("É")


def test_r1_minusculo_acentuado_nao_soma():
    assert digitSum("é") == 0


# Mistura com símbolos e dígitos
def test_r1_mistura_completa_ignora_nao_maiusculas():
    assert digitSum("a1B2 c3D!") == ord("B") + ord("D")


# Repetição de maiúsculas
def test_r1_maiusculas_repetidas_somam_todas():
    assert digitSum("AAA") == 65 * 3


# Entrada de tipo inválido (comportamento atual: a função não trata)
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_entrada_lista_de_caracteres_funciona():
    # Iterável de strings de um caractere também é aceito pelo generator
    assert digitSum(["A", "b", "C"]) == ord("A") + ord("C")
