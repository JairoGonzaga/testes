import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_abre_sem_fechar_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_exemplo_docstring_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_exemplo_docstring_aninhados_e_sequenciais_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_exemplo_docstring_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: laço vazio (string vazia) -> depth == 0 -> True
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: ramo `if b == "<"` (incrementa depth)
# ---------------------------------------------------------------------------

def test_r1_unico_abre_incrementa_depth_e_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_apenas_aberturas_retorna_false():
    assert correct_bracketing("<<<") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: ramo `else` (decrementa depth) e limite `depth < 0`
# ---------------------------------------------------------------------------

def test_r1_unico_fecha_gera_depth_negativo_retorna_false():
    # depth vai a -1 -> `depth < 0` verdadeiro (limite inferior)
    assert correct_bracketing(">") is False


def test_r1_fecha_no_limite_zero_nao_dispara_retorno_antecipado():
    # depth chega exatamente a 0 e não fica negativo -> segue o laço
    assert correct_bracketing("<>") is True


def test_r1_depth_zero_mais_fechamento_retorna_false_no_ponto_exato():
    # depth == 0 após "<>" e depois ">" -> depth == -1 < 0
    assert correct_bracketing("<>>") is False


def test_r1_fechamento_logo_no_inicio_retorna_false_sem_percorrer_resto():
    assert correct_bracketing("><") is False


def test_r1_fechamento_extra_no_meio_retorna_false():
    assert correct_bracketing("<><>>") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: retorno final `depth == 0` (verdadeiro e falso)
# ---------------------------------------------------------------------------

def test_r1_depth_final_zero_retorna_true():
    assert correct_bracketing("<><>") is True


def test_r1_depth_final_positivo_retorna_false():
    # Nunca fica negativo, mas termina com depth == 1
    assert correct_bracketing("<<>") is False


def test_r1_depth_final_positivo_apos_pares_retorna_false():
    assert correct_bracketing("<><><") is False


def test_r1_aninhamento_profundo_balanceado_retorna_true():
    assert correct_bracketing("<<<<>>>>") is True


def test_r1_aninhamento_profundo_desbalanceado_retorna_false():
    assert correct_bracketing("<<<<>>>") is False


# ---------------------------------------------------------------------------
# R1 — Caracteres fora do alfabeto: qualquer caractere que não seja "<"
# é tratado como fechamento (ramo else). Comportamento atual fixado.
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_bracket_tratado_como_fechamento_retorna_false():
    # "a" cai no else -> depth -1 -> False
    assert correct_bracketing("a") is False


def test_r1_caractere_nao_bracket_apos_abertura_fecha_par():
    # "<a" -> depth 1 -> depth 0 -> True
    assert correct_bracketing("<a") is True


def test_r1_espaco_tratado_como_fechamento():
    assert correct_bracketing(" ") is False


def test_r1_espaco_apos_abertura_fecha_par():
    assert correct_bracketing("< ") is True


def test_r1_maiusculo_maior_que_tratado_como_fechamento():
    # ">" é fechamento; "<" é abertura; qualquer outro é fechamento
    assert correct_bracketing("<>") is True
    assert correct_bracketing("<X") is True
    assert correct_bracketing("X<") is False


# ---------------------------------------------------------------------------
# R1 — Entradas de tipo inválido: o código não valida tipos. Fixa o
# comportamento atual (None levanta TypeError ao iterar).
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_strings_funciona_por_iteracao():
    # Lista de símbolos também é iterável; comportamento atual é avaliar
    # cada elemento: "<" abre, ">" fecha.
    assert correct_bracketing(["<", ">"]) is True
    assert correct_bracketing([">"]) is False
