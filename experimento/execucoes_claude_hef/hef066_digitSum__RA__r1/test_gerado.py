import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos


def test_r1_exemplo_string_vazia():
    # Caminho: if s == "" -> retorno 0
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


# R1 — Caminho do if: string vazia retorna 0 imediatamente


def test_r1_string_vazia_retorna_zero_inteiro():
    resultado = digitSum("")
    assert resultado == 0
    assert isinstance(resultado, int)


# R1 — Caminho do generator: strings sem maiúsculas retornam 0


def test_r1_somente_minusculas_retorna_zero():
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_digitos_retorna_zero():
    assert digitSum("0123456789") == 0


def test_r1_somente_espacos_e_pontuacao_retorna_zero():
    assert digitSum(" .,;!?-_") == 0


# R1 — Valores-limite de caracteres maiúsculos (A-Z)


def test_r1_limite_inferior_maiusculo_A():
    # 'A' = 65 é o primeiro maiúsculo ASCII
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculo_Z():
    # 'Z' = 90 é o último maiúsculo ASCII
    assert digitSum("Z") == 90


def test_r1_limite_logo_abaixo_de_A_nao_conta():
    # '@' = 64, imediatamente anterior a 'A'
    assert digitSum("@") == 0


def test_r1_limite_logo_acima_de_Z_nao_conta():
    # '[' = 91, imediatamente posterior a 'Z'
    assert digitSum("[") == 0


def test_r1_limite_logo_acima_de_z_nao_conta():
    # '{' = 123, imediatamente posterior a 'z'
    assert digitSum("{") == 0


def test_r1_limite_logo_abaixo_de_a_nao_conta():
    # '`' = 96, imediatamente anterior a 'a'
    assert digitSum("`") == 0


def test_r1_limites_maiusculos_combinados():
    # 'A' + 'Z' = 65 + 90 = 155
    assert digitSum("AZ") == 155


def test_r1_limites_minusculos_a_e_z_nao_contam():
    assert digitSum("az") == 0


# R1 — Soma acumulada de múltiplos maiúsculos


def test_r1_soma_multiplos_maiusculos_iguais():
    # 'B' = 66, três ocorrências = 198
    assert digitSum("BBB") == 198


def test_r1_soma_alfabeto_maiusculo_completo():
    # soma de 65..90 = (65 + 90) * 26 / 2 = 2015
    assert digitSum("ABCDEFGHIJKLMNOPQRSTUVWXYZ") == 2015


def test_r1_ordem_dos_caracteres_nao_altera_soma():
    assert digitSum("AB") == digitSum("BA") == 131


def test_r1_maiusculos_intercalados_com_minusculos():
    # 'A' (65) + 'B' (66) = 131
    assert digitSum("aAbBc") == 131


# R1 — Caracteres não-ASCII e Unicode


def test_r1_maiusculo_nao_ascii_contado_pelo_ord():
    # 'É' é maiúsculo (isupper() True), ord('É') = 201
    assert digitSum("É") == 201


def test_r1_maiusculo_grego_contado():
    # 'Σ' (U+03A3) é maiúsculo, ord = 931
    assert digitSum("Σ") == 931


def test_r1_minusculo_nao_ascii_nao_conta():
    # 'é' é minúsculo, isupper() False
    assert digitSum("é") == 0


def test_r1_mistura_ascii_e_nao_ascii():
    # 'A' (65) + 'É' (201) = 266
    assert digitSum("AÉé") == 266


# R1 — Entradas inválidas (comportamento atual)


def test_r1_none_levanta_type_error():
    # sem tratamento: None == "" é False, depois iterar None levanta TypeError
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_lista_de_caracteres_funciona_como_string():
    # iterável de strings de um caractere também é aceito
    assert digitSum(["A", "b", "C"]) == 65 + 67


def test_r1_lista_vazia_retorna_zero_via_generator():
    # [] != "" então não entra no if; generator vazio soma 0
    assert digitSum([]) == 0
