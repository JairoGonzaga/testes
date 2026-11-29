"""Testes de regressão para correct_bracketing.

Fixam o comportamento atual da função. Se alguma mudança futura alterar
o resultado para estas entradas, o teste correspondente deve falhar.
"""
import pytest

from alvo import correct_bracketing


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento documentado)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_um_abre_sem_fecha_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_docstring_exemplo_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_docstring_exemplo_aninhados_e_sequenciais_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_docstring_exemplo_fecha_antes_de_abrir_retorna_false():
    assert correct_bracketing("><<>") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: laço vazio (nenhuma iteração) e retorno final depth == 0
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_true():
    # Laço não executa; depth == 0 -> True
    assert correct_bracketing("") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: ramo "if b == '<'" (depth += 1)
# ---------------------------------------------------------------------------

def test_r1_unico_abre_incrementa_depth_e_retorna_false():
    # depth sobe para 1; não é < 0; retorno final depth == 0 -> False
    assert correct_bracketing("<") is False


def test_r1_varios_abre_sem_fechar_retorna_false():
    assert correct_bracketing("<<<") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: ramo "else" (depth -= 1) sem atingir negativo
# ---------------------------------------------------------------------------

def test_r1_abre_seguido_de_fecha_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_varios_pares_sequenciais_retorna_true():
    assert correct_bracketing("<><><>") is True


def test_r1_pares_aninhados_retorna_true():
    assert correct_bracketing("<<>>") is True


# ---------------------------------------------------------------------------
# R1 — Caminho: "if depth < 0: return False" (valor-limite: exatamente -1)
# ---------------------------------------------------------------------------

def test_r1_unico_fecha_depth_menor_que_zero_retorna_false():
    # depth vai para -1 -> return False imediatamente
    assert correct_bracketing(">") is False


def test_r1_fecha_no_limite_depth_zero_nao_dispara_retorno_antecipado():
    # depth chega a 0 (não < 0) após o primeiro par; o retorno final decide
    assert correct_bracketing("<>") is True


def test_r1_fecha_extra_apos_par_valido_retorna_false():
    # depth: 1 -> 0 -> -1 -> return False
    assert correct_bracketing("<>>") is False


def test_r1_fecha_extra_no_meio_retorna_false():
    assert correct_bracketing("<><>>") is False


def test_r1_fecha_antes_de_abrir_no_inicio_retorna_false():
    assert correct_bracketing("><") is False


# ---------------------------------------------------------------------------
# R1 — Caminho: retorno final "depth == 0" (lado False e lado True)
# ---------------------------------------------------------------------------

def test_r1_retorno_final_depth_positivo_retorna_false():
    # Nunca fica negativo, mas termina com depth == 1
    assert correct_bracketing("<<>") is False


def test_r1_retorno_final_depth_zero_retorna_true():
    assert correct_bracketing("<<>>") is True


def test_r1_retorno_final_depth_zero_apos_muitos_pares_retorna_true():
    assert correct_bracketing("<" * 10 + ">" * 10) is True


def test_r1_retorno_final_depth_positivo_com_muitos_abre_retorna_false():
    assert correct_bracketing("<" * 10 + ">" * 9) is False


# ---------------------------------------------------------------------------
# R1 — Entradas com caracteres fora do alfabeto "<" / ">"
# (o código trata qualquer caractere que não seja "<" como fechamento)
# ---------------------------------------------------------------------------

def test_r1_caractere_fora_do_alfabeto_conta_como_fechamento_retorna_false():
    # "a" é tratado como ">" -> depth fica negativo
    assert correct_bracketing("a") is False


def test_r1_par_com_caractere_fora_do_alfabeto_como_fechamento_retorna_true():
    # "<a" -> depth: 1 -> 0 -> True
    assert correct_bracketing("<a") is True


def test_r1_espaco_tratado_como_fechamento_retorna_false():
    assert correct_bracketing(" ") is False


def test_r1_espaco_entre_par_tratado_como_fechamento_retorna_false():
    # "< >": depth 1 -> 0 -> -1
    assert correct_bracketing("< >") is False


# ---------------------------------------------------------------------------
# R1 — Entradas não-string (comportamento atual: iteração sobre o objeto)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        correct_bracketing(123)


def test_r1_lista_de_strings_iterada_por_elemento():
    # Lista de caracteres funciona por iteração; elementos "<" e ">" são válidos
    assert correct_bracketing(["<", ">"]) is True


def test_r1_lista_vazia_retorna_true():
    assert correct_bracketing([]) is True


def test_r1_lista_com_elemento_nao_string_comparado_como_fechamento():
    # Elemento 1 não é "<" -> conta como fechamento -> depth -1
    assert correct_bracketing([1]) is False
