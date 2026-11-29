import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring: "<" sem fechamento é False; pares balanceados são True;
# fechamento antes da abertura ou desbalanceamento são False.

def test_r1_unico_abre_sem_fechar_retorna_false():
    assert correct_bracketing("<") is False


def test_r1_par_simples_retorna_true():
    assert correct_bracketing("<>") is True


def test_r1_aninhamento_balanceado_retorna_true():
    assert correct_bracketing("<<><>>") is True


def test_r1_fechamento_antes_de_abertura_retorna_false():
    assert correct_bracketing("><<>") is False


# R1 — Valores-limite: cadeia vazia não possui brackets a fechar.

def test_r1_string_vazia_retorna_true():
    assert correct_bracketing("") is True


# R1 — Apenas fechamentos não possuem abertura correspondente.

def test_r1_apenas_fechamento_retorna_false():
    assert correct_bracketing(">") is False


def test_r1_multiplos_fechamentos_sem_abertura_retorna_false():
    assert correct_bracketing(">>") is False


# R1 — Aberturas sem fechamento correspondente, em quantidade maior que 1.

def test_r1_multiplas_aberturas_sem_fechar_retorna_false():
    assert correct_bracketing("<<") is False


def test_r1_aberturas_excedentes_apos_par_retorna_false():
    assert correct_bracketing("<><") is False


# R1 — Pares balanceados em sequência (não aninhados) são válidos.

def test_r1_pares_sequenciais_retorna_true():
    assert correct_bracketing("<><>") is True


# R1 — Aninhamento bem formado com profundidade maior.

def test_r1_aninhamento_profundo_retorna_true():
    assert correct_bracketing("<<<>>>") is True


# R1 — Fechamento que aparece antes do par correspondente invalida a cadeia,
# mesmo que a contagem total de "<" e ">" seja igual.

def test_r1_fechamento_fora_de_ordem_retorna_false():
    assert correct_bracketing("><") is False


def test_r1_fechamento_no_meio_antes_de_abertura_retorna_false():
    assert correct_bracketing("<><<>>>") is False
