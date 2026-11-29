import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 — Comprimento mínimo: a string precisa ter pelo menos 3 caracteres.
# Limite: len < 3 -> False ; len == 3 -> avalia os trigramas.
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_um_caractere_retorna_false():
    assert is_happy("a") is False


def test_r1_dois_caracteres_distintos_retorna_false():
    # Mesmo sem repetição, comprimento 2 é insuficiente.
    assert is_happy("ab") is False


def test_r1_dois_caracteres_iguais_retorna_false():
    assert is_happy("aa") is False


def test_r1_limite_comprimento_tres_distintos_retorna_true():
    # Limite inferior exato (len == 3) com letras distintas.
    assert is_happy("abc") is True


def test_r1_limite_comprimento_tres_com_repeticao_retorna_false():
    assert is_happy("aab") is False


# ---------------------------------------------------------------------------
# R2 — Cada janela de 3 letras consecutivas deve ter letras distintas.
# O código verifica: s[i]==s[i+1], s[i+1]==s[i+2], s[i]==s[i+2].
# ---------------------------------------------------------------------------

def test_r2_repeticao_nas_duas_primeiras_posicoes_retorna_false():
    # Ramo s[i] == s[i+1]
    assert is_happy("aab") is False


def test_r2_repeticao_nas_duas_ultimas_posicoes_retorna_false():
    # Ramo s[i+1] == s[i+2]
    assert is_happy("baa") is False


def test_r2_repeticao_nas_extremidades_retorna_false():
    # Ramo s[i] == s[i+2], com os meios diferentes
    assert is_happy("aba") is False


def test_r2_repeticao_no_meio_da_string_retorna_false():
    # Violação ocorre em janela não inicial.
    assert is_happy("abcca") is False


def test_r2_repeticao_em_janela_final_retorna_false():
    assert is_happy("abcdd") is False


def test_r2_repeticao_nao_consecutiva_a_distancia_maior_que_dois_retorna_true():
    # 'a' se repete em posições 0 e 3, mas não dentro de uma mesma janela de 3.
    assert is_happy("abca") is True


def test_r2_todas_janelas_distintas_retorna_true():
    assert is_happy("abcd") is True


def test_r2_janela_com_tres_iguais_retorna_false():
    assert is_happy("aaa") is False


# ---------------------------------------------------------------------------
# R1 + R2 — Exemplos da docstring (valores de referência).
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# Cobertura de caminhos adicionais e entradas não usuais.
# ---------------------------------------------------------------------------

def test_r2_laco_percorre_todas_janelas_sem_violacao_retorna_true():
    # String longa, sem violação em nenhuma janela.
    assert is_happy("abcabcabcabc") is True


def test_r2_violacao_apenas_na_ultima_janela_de_string_longa_retorna_false():
    assert is_happy("abcabcabcabcc") is False


def test_r2_violacao_no_inicio_de_string_longa_retorna_false():
    assert is_happy("aabcabcabc") is False


def test_r2_caracteres_nao_ascii_distintos_retorna_true():
    assert is_happy("áéí") is True


def test_r2_caracteres_nao_ascii_repetidos_retorna_false():
    assert is_happy("áéá") is False


def test_r2_maiusculas_e_minusculas_sao_diferentes_retorna_true():
    # Comparação é sensível a caixa: 'a' != 'A'.
    assert is_happy("aAa") is True


def test_r2_espacos_e_digitos_tratados_como_caracteres_retorna_true():
    assert is_happy("1 2") is True


def test_r2_espacos_repetidos_retorna_false():
    assert is_happy("a  b") is False
