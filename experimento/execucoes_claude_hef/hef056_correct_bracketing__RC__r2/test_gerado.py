"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual da função. Qualquer mudança que altere
o resultado para essas entradas deve fazer o teste falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_abre_sem_fechar_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_docstring_exemplo_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_docstring_exemplo_aninhado_e_sequencial_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_docstring_exemplo_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: entrada vazia (laço não executa, depth == 0)
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 - Caminho: `if b == "<"` verdadeiro (incremento de depth)
# ---------------------------------------------------------------------------

def test_r1_unico_abre_incrementa_depth_e_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_multiplos_abre_sem_fechar_retorna_false():
    assert correct_bracketing("<<<") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: `else` (qualquer caractere diferente de "<" decrementa depth)
# ---------------------------------------------------------------------------

def test_r1_unico_fecha_gera_depth_negativo_e_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_multiplos_fecha_sem_abrir_retorna_false():
    assert correct_bracketing(">>>") is False


# ---------------------------------------------------------------------------
# R1 - Limite da condição `if depth < 0` (valor exatamente 0 vs -1)
# ---------------------------------------------------------------------------

def test_r1_depth_zero_nao_dispara_retorno_antecipado_par_completo():
    # depth passa por 1 e volta a 0; nunca fica < 0
    assert correct_bracketing("<>") is True


def test_r1_depth_chega_a_menos_um_no_meio_retorna_false_mesmo_com_saldo_final_zero():
    # saldo final seria 0, mas depth < 0 ocorre antes -> retorno antecipado False
    assert correct_bracketing("><") is False


def test_r1_depth_negativo_so_no_final_retorna_false():
    # sobra um ">" além dos pares: depth vai a -1 no último caractere
    assert correct_bracketing("<><>>") is False


# ---------------------------------------------------------------------------
# R1 - Limite da condição final `depth == 0`
# ---------------------------------------------------------------------------

def test_r1_depth_final_positivo_retorna_false():
    assert correct_bracketing("<<>") is False


def test_r1_depth_final_zero_retorna_true():
    assert correct_bracketing("<<>>") is True


def test_r1_depth_final_positivo_grande_retorna_false():
    assert correct_bracketing("<" * 50 + ">" * 49) is False


def test_r1_depth_final_zero_grande_retorna_true():
    assert correct_bracketing("<" * 50 + ">" * 50) is True


# ---------------------------------------------------------------------------
# R1 - Pares sequenciais e aninhados
# ---------------------------------------------------------------------------

def test_r1_pares_sequenciais_retornam_true():
    assert correct_bracketing("<><><>") is True


def test_r1_pares_aninhados_retornam_true():
    assert correct_bracketing("<<<>>>") is True


def test_r1_aninhamento_misto_retorna_true():
    assert correct_bracketing("<<><>><>") is True


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / caracteres fora de "<" e ">"
# (o código trata qualquer caractere que não seja "<" como fechamento)
# ---------------------------------------------------------------------------

def test_r1_espaco_tratado_como_fechamento_retorna_false():
    assert correct_bracketing(" ") is False


def test_r1_espaco_entre_par_tratado_como_fechamento_retorna_false():
    # "< >": depth 1, depois ' ' -> 0, depois '>' -> -1
    assert correct_bracketing("< >") is False


def test_r1_letra_tratada_como_fechamento_retorna_false():
    assert correct_bracketing("a") is False


def test_r1_letra_apos_abre_fecha_par_retorna_true():
    # "<a": depth 1 -> 0 ('a' como fechamento) -> True
    assert correct_bracketing("<a") is True


def test_r1_caractere_numerico_tratado_como_fechamento():
    assert correct_bracketing("<1") is True


def test_r1_parenteses_tratados_como_fechamento_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_colchetes_fechando_abre_sem_erro_retorna_true():
    # "<]": ']' é tratado como fechamento
    assert correct_bracketing("<]") is True


@pytest.mark.parametrize("entrada", ["<<", "<<<", "<<<<"])
def test_r1_somente_aberturas_retornam_false(entrada):
    assert correct_bracketing(entrada) is False


@pytest.mark.parametrize("entrada", [">", ">>", ">>>>"])
def test_r1_somente_fechamentos_retornam_false(entrada):
    assert correct_bracketing(entrada) is False


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("", True),
        ("<>", True),
        ("<<>>", True),
        ("<><>", True),
        ("<", False),
        (">", False),
        ("><", False),
        ("<><>>", False),
        ("<<><>>", True),
        ("><<>", False),
    ],
)
def test_r1_tabela_de_casos_regressao(entrada, esperado):
    assert correct_bracketing(entrada) is esperado
