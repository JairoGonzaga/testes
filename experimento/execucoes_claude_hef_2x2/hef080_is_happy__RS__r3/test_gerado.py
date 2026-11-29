import pytest
from alvo import is_happy


# R1 — Comprimento menor que 3 retorna False (ramo `len(s) < 3`)

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_um_caractere_retorna_false():
    assert is_happy("a") is False


def test_r1_dois_caracteres_iguais_retorna_false():
    assert is_happy("aa") is False


def test_r1_dois_caracteres_distintos_retorna_false():
    assert is_happy("ab") is False


# R1 — Limite: comprimento exatamente 3 entra no laço

def test_r1_limite_tres_caracteres_distintos_retorna_true():
    assert is_happy("adb") is True


def test_r1_limite_tres_caracteres_com_primeiro_igual_segundo_retorna_false():
    assert is_happy("aab") is False


# R2 — Os três caracteres consecutivos devem ser distintos (condições do laço)

def test_r2_par_inicial_igual_retorna_false():
    # s[i] == s[i+1]
    assert is_happy("aabc") is False


def test_r2_par_central_igual_retorna_false():
    # s[i+1] == s[i+2]
    assert is_happy("abbc") is False


def test_r2_extremos_iguais_retorna_false():
    # s[i] == s[i+2]
    assert is_happy("aba") is False


def test_r2_janela_com_todos_iguais_retorna_false():
    assert is_happy("aaa") is False


def test_r2_repeticao_no_fim_retorna_false():
    assert is_happy("xyy") is False


def test_r2_repeticao_no_meio_de_string_longa_retorna_false():
    # janela inicial válida, mas a janela em i=2 falha
    assert is_happy("abcca") is False


def test_r2_repeticao_apenas_na_ultima_janela_retorna_false():
    assert is_happy("abcdd") is False


# R2 — Caminho feliz: todas as janelas distintas

def test_r2_todas_janelas_distintas_retorna_true():
    assert is_happy("abcd") is True


def test_r2_string_longa_sem_repeticao_em_janela_retorna_true():
    assert is_happy("abcabcabc") is True


def test_r2_caracteres_repetidos_a_distancia_maior_que_dois_retorna_true():
    # 'a' se repete, mas nunca dentro de uma mesma janela de 3
    assert is_happy("abca") is True


# R2 — Sensibilidade a maiúsculas/minúsculas (comparação de caracteres)

def test_r2_maiusculas_e_minusculas_sao_distintas_retorna_true():
    assert is_happy("aAb") is True


# Entradas de tipos/conteúdos especiais tratados pelas comparações

def test_r2_espacos_contam_como_caracteres_retorna_true():
    assert is_happy("a b") is True


def test_r2_espacos_consecutivos_iguais_retorna_false():
    assert is_happy("a  b") is False


def test_r2_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r2_digitos_repetidos_retorna_false():
    assert is_happy("1221") is False


# Exemplos explícitos da docstring (fixação do contrato documentado)

@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("a", False),
        ("aa", False),
        ("abcd", True),
        ("aabb", False),
        ("adb", True),
        ("xyy", False),
    ],
)
def test_r1_r2_exemplos_da_docstring(entrada, esperado):
    assert is_happy(entrada) is esperado
