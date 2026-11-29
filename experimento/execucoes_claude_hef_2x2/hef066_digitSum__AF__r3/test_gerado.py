import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos (A-Z).

def test_r1_string_vazia_retorna_zero():
    # Exemplo da docstring: digitSum("") => 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB():
    # Exemplo da docstring: digitSum("abAB") => 131 (A=65 + B=66)
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd():
    # Exemplo da docstring: digitSum("abcCd") => 67 (C=67)
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE():
    # Exemplo da docstring: digitSum("helloE") => 69 (E=69)
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld():
    # Exemplo da docstring: digitSum("woArBld") => 131 (A=65 + B=66)
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa():
    # Exemplo da docstring: digitSum("aAaaaXa") => 153 (A=65 + X=88)
    assert digitSum("aAaaaXa") == 153


def test_r1_somente_minusculas_retorna_zero():
    # Sem maiúsculas, a soma deve ser zero.
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_maiusculas_soma_todos_os_codigos():
    # Todas as letras maiúsculas: soma dos códigos ASCII de A (65) a Z (90).
    expected = sum(range(ord("A"), ord("Z") + 1))
    assert digitSum("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == expected


def test_r1_uma_unica_maiuscula_limite_inferior():
    # Fronteira inferior do intervalo de maiúsculas: 'A' (65).
    assert digitSum("A") == 65


def test_r1_uma_unica_maiuscula_limite_superior():
    # Fronteira superior do intervalo de maiúsculas: 'Z' (90).
    assert digitSum("Z") == 90


def test_r1_caracteres_logo_antes_e_depois_do_intervalo_ignorados():
    # '@' (64) e '[' (91) estão fora do intervalo de maiúsculas e não devem contar.
    assert digitSum("@[") == 0


def test_r1_digitos_e_simbolos_ignorados():
    # Dígitos e símbolos não são maiúsculas; não devem contribuir.
    assert digitSum("123!@#") == 0


def test_r1_maiusculas_misturadas_com_outros_caracteres():
    # Apenas 'Q' (81) e 'W' (87) são maiúsculas: 81 + 87 = 168.
    assert digitSum("1q2W3e!") == 87


def test_r1_maiusculas_repetidas_somam_repetidamente():
    # Cada ocorrência de uma maiúscula é somada.
    assert digitSum("AAA") == 65 * 3
</br>
