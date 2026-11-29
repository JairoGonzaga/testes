import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos (A-Z).

def test_r1_string_vazia_retorna_zero():
    # Exemplo da docstring: digitSum("") => 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB():
    # Exemplo da docstring: apenas 'A' (65) e 'B' (66) são maiúsculos -> 131
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd():
    # Exemplo da docstring: apenas 'C' (67) é maiúsculo -> 67
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE():
    # Exemplo da docstring: apenas 'E' (69) é maiúsculo -> 69
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld():
    # Exemplo da docstring: 'A' (65) + 'B' (66) -> 131
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa():
    # Exemplo da docstring: 'A' (65) + 'X' (88) -> 153
    assert digitSum("aAaaaXa") == 153


def test_r1_somente_minusculas_retorna_zero():
    # Sem caracteres maiúsculos, a soma deve ser zero
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_maiusculas_soma_todos_os_codigos():
    # Todas as letras maiúsculas: soma dos códigos ASCII de 'A' a 'Z'
    esperado = sum(ord(c) for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert digitSum("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == esperado


def test_r1_limite_inferior_maiusculo_A():
    # Fronteira inferior do intervalo de maiúsculas: 'A' (65)
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculo_Z():
    # Fronteira superior do intervalo de maiúsculas: 'Z' (90)
    assert digitSum("Z") == 90


def test_r1_fronteira_abaixo_de_A_nao_contado():
    # '@' (64) está imediatamente abaixo de 'A' e não é maiúsculo
    assert digitSum("@") == 0


def test_r1_fronteira_acima_de_Z_nao_contado():
    # '[' (91) está imediatamente acima de 'Z' e não é maiúsculo
    assert digitSum("[") == 0


def test_r1_fronteira_minuscula_a_nao_contado():
    # 'a' (97) é minúscula e não deve ser somada
    assert digitSum("a") == 0


def test_r1_fronteira_minuscula_z_nao_contado():
    # 'z' (122) é minúscula e não deve ser somada
    assert digitSum("z") == 0


def test_r1_digitos_nao_contados():
    # Dígitos não são caracteres maiúsculos
    assert digitSum("0123456789") == 0


def test_r1_espacos_e_pontuacao_nao_contados():
    # Espaços e pontuação não são maiúsculos
    assert digitSum(" !?.,;") == 0


def test_r1_mistura_com_maiusculas_e_outros_caracteres():
    # Apenas 'A' (65) e 'Z' (90) são somados: 155
    assert digitSum("a1A!Z ") == 155
