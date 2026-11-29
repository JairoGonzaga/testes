import pytest
from alvo import any_int


# ---------------------------------------------------------------------------
# R1 — Retorna True se um dos números for igual à soma dos outros dois,
#      e todos forem inteiros. Caso contrário, False.
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_true_x_plus_y_igual_z():
    assert any_int(5, 2, 7) is True


def test_r1_exemplo_docstring_false_dois_iguais_nao_somam():
    assert any_int(3, 2, 2) is False


def test_r1_exemplo_docstring_true_com_negativo():
    assert any_int(3, -2, 1) is True


def test_r1_exemplo_docstring_false_floats():
    assert any_int(3.6, -2.2, 2) is False


# ---------------------------------------------------------------------------
# R1 / caminho: ramo `if isinstance(...) and ...` — verdadeiro
# ---------------------------------------------------------------------------

def test_r1_caminho_verdadeiro_primeiro_argumento_e_soma():
    # x + y == z
    assert any_int(1, 2, 3) is True


def test_r1_caminho_verdadeiro_segundo_argumento_e_soma():
    # x + z == y
    assert any_int(1, 3, 2) is True


def test_r1_caminho_verdadeiro_terceiro_argumento_e_soma():
    # y + z == x
    assert any_int(3, 1, 2) is True


# ---------------------------------------------------------------------------
# Caminhos de retorno False dentro do bloco inteiro
# ---------------------------------------------------------------------------

def test_r1_caminho_falso_inteiros_sem_relacao_de_soma():
    assert any_int(1, 1, 1) is False


def test_r1_caminho_falso_todos_zero_nao_e_verdadeiro_pelo_codigo_atual():
    # 0 + 0 == 0 -> o código atual devolve True
    assert any_int(0, 0, 0) is True


# ---------------------------------------------------------------------------
# Valores-limite das comparações de igualdade (x+y==z, x+z==y, y+z==x)
# ---------------------------------------------------------------------------

def test_r1_limite_soma_exatamente_igual_true():
    assert any_int(10, 5, 15) is True


def test_r1_limite_soma_uma_unidade_acima_false():
    assert any_int(10, 5, 16) is False


def test_r1_limite_soma_uma_unidade_abaixo_false():
    assert any_int(10, 5, 14) is False


def test_r1_limite_igualdade_via_x_mais_z_igual_y():
    assert any_int(4, 9, 5) is True


def test_r1_limite_igualdade_via_x_mais_z_igual_y_menos_um():
    assert any_int(4, 8, 5) is False


def test_r1_limite_igualdade_via_y_mais_z_igual_x():
    assert any_int(9, 4, 5) is True


def test_r1_limite_igualdade_via_y_mais_z_igual_x_menos_um():
    assert any_int(8, 4, 5) is False


# ---------------------------------------------------------------------------
# Valores negativos e zero como limites
# ---------------------------------------------------------------------------

def test_r1_negativos_soma_verdadeira():
    # -1 + -2 == -3
    assert any_int(-1, -2, -3) is True


def test_r1_negativo_e_zero_true():
    # 0 + 5 == 5
    assert any_int(0, 5, 5) is True


def test_r1_negativo_e_zero_false():
    assert any_int(0, 5, 4) is False


def test_r1_inteiros_grandes_true():
    assert any_int(10**12, 10**12, 2 * 10**12) is True


# ---------------------------------------------------------------------------
# R1 — "todos os números devem ser inteiros": entradas não inteiras -> False
# ---------------------------------------------------------------------------

def test_r1_float_no_primeiro_argumento_retorna_false():
    # 2.0 + 3 == 5, mas 2.0 não é int -> False
    assert any_int(2.0, 3, 5) is False


def test_r1_float_no_segundo_argumento_retorna_false():
    assert any_int(2, 3.0, 5) is False


def test_r1_float_no_terceiro_argumento_retorna_false():
    assert any_int(2, 3, 5.0) is False


def test_r1_float_fracionario_retorna_false():
    assert any_int(3.6, -2.2, 2) is False


def test_r1_string_retorna_false():
    assert any_int("1", 2, 3) is False


def test_r1_none_retorna_false():
    assert any_int(None, 2, 3) is False


def test_r1_lista_retorna_false():
    assert any_int([1], 2, 3) is False


def test_r1_bool_true_e_tratado_como_int_pelo_isinstance():
    # bool é subclasse de int em Python: isinstance(True, int) == True
    # True + 1 == 2 -> o código atual devolve True
    assert any_int(True, 1, 2) is True


def test_r1_bool_false_e_tratado_como_int_pelo_isinstance():
    # False + 0 == 0 -> o código atual devolve True
    assert any_int(False, 0, 0) is True


def test_r1_complexo_retorna_false():
    assert any_int(1 + 0j, 2, 3) is False


# ---------------------------------------------------------------------------
# Retorno sempre booleano
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "args",
    [(5, 2, 7), (3, 2, 2), (3.6, -2.2, 2), ("a", 1, 2)],
)
def test_r1_retorno_e_sempre_bool(args):
    assert isinstance(any_int(*args), bool)
