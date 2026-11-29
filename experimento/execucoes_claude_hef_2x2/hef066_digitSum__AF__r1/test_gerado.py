import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos (A-Z)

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
    # Sem caracteres maiúsculos, a soma deve ser 0
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_maiusculas_soma_todos():
    # Todos os maiúsculos devem ser somados: A(65)+B(66)+C(67)=198
    assert digitSum("ABC") == 198


def test_r1_fronteira_inferior_maiusculo_A():
    # 'A' é o menor maiúsculo (65); 'A' isolado deve retornar 65
    assert digitSum("A") == 65


def test_r1_fronteira_superior_maiusculo_Z():
    # 'Z' é o maior maiúsculo (90); 'Z' isolado deve retornar 90
    assert digitSum("Z") == 90


def test_r1_fronteira_abaixo_de_A_nao_contado():
    # '@' (64) é o caractere imediatamente anterior a 'A' e não é maiúsculo
    assert digitSum("@") == 0


def test_r1_fronteira_acima_de_Z_nao_contado():
    # '[' (91) é o caractere imediatamente posterior a 'Z' e não é maiúsculo
    assert digitSum("[") == 0


def test_r1_fronteira_minusculas_nao_contadas():
    # 'a' (97) e 'z' (122) são minúsculos e não entram na soma
    assert digitSum("az") == 0


def test_r1_digitos_e_simbolos_nao_contados():
    # Dígitos e símbolos não são maiúsculos e não entram na soma
    assert digitSum("0123456789!@#$%") == 0


def test_r1_mistura_com_digitos_e_simbolos():
    # Apenas 'A'(65) e 'Z'(90) contam: 155
    assert digitSum("1A2!Z3") == 155


def test_r1_maiusculo_repetido_soma_cada_ocorrencia():
    # 'A' três vezes: 65*3 = 195
    assert digitSum("AAA") == 195
