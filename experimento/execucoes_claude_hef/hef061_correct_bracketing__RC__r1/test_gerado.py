import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_unico_parentese_aberto_retorna_false():
    assert correct_bracketing("(") is False


def test_r1_docstring_par_simples_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_docstring_pares_aninhados_retorna_true():
    assert correct_bracketing("(()())") is True


def test_r1_docstring_fechamento_antes_de_abertura_retorna_false():
    assert correct_bracketing(")(()") is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e do if depth < 0
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    # Laço não executa; depth == 0 -> True
    assert correct_bracketing("") is True


def test_r1_somente_fechamento_retorna_false():
    # Primeiro caractere ")" -> depth = -1 -> return False imediatamente
    assert correct_bracketing(")") is False


def test_r1_fechamento_sem_abertura_no_inicio_retorna_false():
    # depth < 0 disparado na primeira iteração (ramo else)
    assert correct_bracketing(")()") is False


def test_r1_fechamento_extra_no_fim_retorna_false():
    # depth chega a 0 e depois vai a -1 -> early return False
    assert correct_bracketing("())") is False


def test_r1_depth_negativo_so_no_fim_com_saldo_positivo_anterior_retorna_false():
    # Abre dois, fecha três: depth passa por 1, 0, -1
    assert correct_bracketing("(()))") is False


def test_r1_abertura_sem_fechamento_retorna_false():
    # Laço termina com depth > 0 -> return depth == 0 -> False
    assert correct_bracketing("((") is False


def test_r1_abertura_excedente_apos_par_completo_retorna_false():
    assert correct_bracketing("()(") is False


def test_r1_depth_nunca_negativo_mas_termina_positivo_retorna_false():
    assert correct_bracketing("(()") is False


def test_r1_depth_zera_varias_vezes_retorna_true():
    # depth volta a 0 repetidamente sem jamais ficar negativo
    assert correct_bracketing("()()()") is True


def test_r1_aninhamento_profundo_balanceado_retorna_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_aninhamento_profundo_desbalanceado_retorna_false():
    assert correct_bracketing("((((())))") is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite de depth (0 e -1) e de comprimento
# ---------------------------------------------------------------------------

def test_r1_limite_depth_exatamente_zero_no_meio_retorna_true():
    # depth atinge 0 no meio e não é < 0
    assert correct_bracketing("()(") is False  # controle: termina em 1
    assert correct_bracketing("()()") is True


def test_r1_limite_depth_minus_um_exato_retorna_false():
    assert correct_bracketing(")") is False


def test_r1_limite_depth_um_sem_retorno_antecipado_retorna_false():
    # depth == 1 no fim: não passa por depth < 0, mas depth == 0 é falso
    assert correct_bracketing("(") is False


def test_r1_comprimento_par_minimo_retorna_true():
    assert correct_bracketing("()") is True


def test_r1_comprimento_impar_retorna_false():
    assert correct_bracketing("()(") is False


# ---------------------------------------------------------------------------
# R1 — Entradas com caracteres fora do alfabeto (comportamento atual: tratados como ")")
# ---------------------------------------------------------------------------

def test_r1_caractere_nao_parentese_e_tratado_como_fechamento_retorna_false():
    # Qualquer caractere diferente de "(" decrementa depth
    assert correct_bracketing("a") is False


def test_r1_caractere_nao_parentese_apos_abertura_decrementa_depth():
    # "(" + "x": depth 1 -> 0 -> True
    assert correct_bracketing("(x") is True






# ---------------------------------------------------------------------------
# R1 — Tipo de entrada inválido (comportamento atual: lança TypeError)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_strings_iteravel_sem_erro_mas_comparacao_correta():
    # Iterar sobre lista: cada item é comparado com "("
    assert correct_bracketing(["(", ")"]) is True
    assert correct_bracketing([")"]) is False
