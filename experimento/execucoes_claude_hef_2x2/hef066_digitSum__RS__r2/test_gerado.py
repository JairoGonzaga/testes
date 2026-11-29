import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos

# Exemplos da docstring
def test_r1_string_vazia_retorna_zero():
    assert digitSum("") == 0


def test_r1_abAB_soma_apenas_maiusculos():
    # 'A' = 65, 'B' = 66 -> 131
    assert digitSum("abAB") == 131


def test_r1_abcCd_soma_apenas_maiusculos():
    # 'C' = 67 -> 67
    assert digitSum("abcCd") == 67


def test_r1_helloE_soma_apenas_maiusculos():
    # 'E' = 69 -> 69
    assert digitSum("helloE") == 69


def test_r1_woArBld_soma_apenas_maiusculos():
    # 'A' = 65, 'B' = 66 -> 131
    assert digitSum("woArBld") == 131


def test_r1_aAaaaXa_soma_apenas_maiusculos():
    # 'A' = 65, 'X' = 88 -> 153
    assert digitSum("aAaaaXa") == 153


# R1 — Caminhos do código

def test_r1_caminho_if_s_vazio_retorna_zero_sem_iterar():
    # Ramo `if s == ""` verdadeiro
    assert digitSum("") == 0


def test_r1_caminho_sem_maiusculas_retorna_zero():
    # Ramo do `else 0` em todos os caracteres
    assert digitSum("abcdefg") == 0


def test_r1_caminho_somente_minusculas_retorna_zero():
    assert digitSum("zyx") == 0


def test_r1_caminho_somente_maiusculas():
    # Todos os caracteres usam o ramo `ord(char)`
    assert digitSum("ABC") == 65 + 66 + 67


def test_r1_caminho_maiuscula_unica():
    assert digitSum("A") == 65


def test_r1_caminho_maiuscula_no_inicio():
    assert digitSum("Ab") == 65


def test_r1_caminho_maiuscula_no_fim():
    assert digitSum("bA") == 65


def test_r1_caminho_maiusculas_intercaladas_com_minusculas():
    assert digitSum("aBcDeF") == 66 + 68 + 70


def test_r1_caminho_string_com_um_caractere_minusculo_retorna_zero():
    assert digitSum("a") == 0


# R1 — Valores-limite do isupper() (fronteiras ASCII)

def test_r1_limite_inferior_maiusculas_A():
    # 'A' = 65, primeiro maiúsculo ASCII
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculas_Z():
    # 'Z' = 90, último maiúsculo ASCII
    assert digitSum("Z") == 90


def test_r1_limite_antes_de_A_at_sign_nao_soma():
    # '@' = 64, imediatamente antes de 'A'
    assert digitSum("@") == 0


def test_r1_limite_depois_de_Z_bracket_nao_soma():
    # '[' = 91, imediatamente depois de 'Z'
    assert digitSum("[") == 0


def test_r1_limite_antes_de_a_backtick_nao_soma():
    # '`' = 96, imediatamente antes de 'a'
    assert digitSum("`") == 0


def test_r1_limite_depois_de_z_brace_nao_soma():
    # '{' = 123, imediatamente depois de 'z'
    assert digitSum("{") == 0


def test_r1_limite_mistura_fronteiras_ASCII():
    # '@'(64) e '['(91) não somam; 'A'(65) e 'Z'(90) somam
    assert digitSum("@A[Z`a{") == 65 + 90


# R1 — Entradas não alfabéticas e caracteres especiais

def test_r1_digitos_nao_somam():
    assert digitSum("0123456789") == 0


def test_r1_espacos_e_pontuacao_nao_somam():
    assert digitSum(" !?.,;:") == 0


def test_r1_quebra_de_linha_e_tab_nao_somam():
    assert digitSum("\n\t\r") == 0


def test_r1_misto_com_digitos_e_pontuacao_soma_apenas_maiusculas():
    assert digitSum("1A2!B3") == 65 + 66


# R1 — Caracteres Unicode

def test_r1_unicode_maiuscula_acentuada_soma_codigo_ord():
    # 'É' = U+00C9 = 201, isupper() True -> soma ord
    assert digitSum("É") == 201


def test_r1_unicode_minuscula_acentuada_nao_soma():
    # 'é' não é maiúscula
    assert digitSum("é") == 0


def test_r1_unicode_maiuscula_grega_soma_codigo_ord():
    # 'Ω' = U+03A9 = 937
    assert digitSum("Ω") == 937


def test_r1_unicode_mistura_ascii_e_nao_ascii():
    # 'A'(65) + 'É'(201)
    assert digitSum("AÉé") == 65 + 201


# R1 — Tipos de entrada inválidos

def test_r1_entrada_none_levanta_type_error():
    # `None == ""` é False; iterar None levanta TypeError
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_entrada_lista_de_strings_levanta_attribute_error():
    # Lista itera strings de tamanho >1; 'ABC'.isupper() não é chamado em
    # elemento de lista: 'ABC'.isupper() existe, mas ord('ABC') falha
    with pytest.raises(TypeError):
        digitSum(["A", "B"])


def test_r1_entrada_bytes_levanta_type_error():
    # Bytes iteram como int; int não tem isupper()
    with pytest.raises(AttributeError):
        digitSum(b"AB")
